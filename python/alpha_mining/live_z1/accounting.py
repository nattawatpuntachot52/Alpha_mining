"""Read-only FIFO projection of managed fills, independent of execution TP lots."""

from collections import deque
from datetime import datetime, timezone
from typing import Any


def timestamp_ms(value: str) -> int:
    try:
        return int(
            datetime.fromisoformat(value.replace("Z", "+00:00")).timestamp() * 1000
        )
    except (ValueError, TypeError):
        return 0


def utc_timestamp(value: int) -> str:
    return (
        datetime.fromtimestamp(value / 1000, timezone.utc)
        .replace(microsecond=0)
        .isoformat()
        .replace("+00:00", "Z")
    )


def fifo_accounting(lots: list[dict], trades: list[dict]) -> dict[str, Any]:
    """Use fills once, supplement only uncovered lot quantities with labelled estimates."""
    by_id = {int(lot["lot_id"]): lot for lot in lots}
    by_order = {}
    by_client = {}
    for lot in lots:
        for side, stem in (("BUY", "buy"), ("SELL", "sell")):
            if lot.get(f"{stem}_order_id"):
                by_order[(side, str(lot[f"{stem}_order_id"]))] = lot
            if lot.get(f"client_{stem}_id"):
                by_client[(side, lot[f"client_{stem}_id"])] = lot
    events = []
    coverage = {}
    unlinked_sides = set()
    warnings = set()
    for trade in trades:
        side = str(trade["side"]).upper()
        qty = float(trade["qty"])
        if qty <= 0 or side not in ("BUY", "SELL"):
            continue
        lot = (
            by_id.get(int(trade.get("lot_id") or 0))
            or by_order.get((side, str(trade["order_id"])))
            or by_client.get((side, trade.get("client_order_id", "")))
        )
        lot_id = int(lot["lot_id"]) if lot else 0
        ts = int(trade.get("trade_time_ms") or 0)
        quality = "fill"
        if not ts:
            ts = timestamp_ms(trade["recorded_utc"])
            quality = "recorded_time_estimate"
            warnings.add(
                "Some fill times use recording time because execution time is unavailable."
            )
        if not lot:
            unlinked_sides.add(side)
            warnings.add(
                "Some fills have no execution-lot link. Legacy supplementation for that side is withheld to avoid duplicate accounting."
            )
        fee = float(trade["commission"])
        cost = qty * float(trade["price"])
        totals = coverage.setdefault((lot_id, side), [0.0, 0.0, 0.0])
        totals[0] += qty
        totals[1] += cost
        totals[2] += fee
        stem = "buy" if side == "BUY" else "sell"
        events.append(
            dict(
                side=side,
                qty=qty,
                price=float(trade["price"]),
                fee=fee,
                ts_ms=ts,
                trade_id=str(trade["trade_id"]),
                lot_id=lot_id,
                client_order_id=trade.get("client_order_id")
                or (lot or {}).get(f"client_{stem}_id", ""),
                model=(lot or {}).get("model_spec") or "UNKNOWN",
                quality=quality,
            )
        )
    for lot in lots:
        for side, stem, price_field in (
            ("BUY", "buy", "avg_entry_price"),
            ("SELL", "sell", "avg_exit_price"),
        ):
            total_qty = float(lot[f"filled_{stem}_qty"] or 0)
            covered_qty, covered_value, covered_fee = coverage.get(
                (int(lot["lot_id"]), side), (0, 0, 0)
            )
            qty = total_qty - covered_qty
            if qty <= 1e-9:
                continue
            if side in unlinked_sides:
                continue
            value = total_qty * float(lot[price_field] or 0) - covered_value
            if value <= 0:
                warnings.add(
                    "Legacy lot totals conflict with recorded fills. Unverified residuals are excluded."
                )
                continue
            ts = timestamp_ms(
                lot["created_utc"] if side == "BUY" else lot["updated_utc"]
            )
            events.append(
                dict(
                    side=side,
                    qty=qty,
                    price=value / qty,
                    fee=float(lot[f"{stem}_fee_usd"] or 0) - covered_fee,
                    ts_ms=ts,
                    trade_id=f"legacy-{lot['lot_id']}-{side}",
                    lot_id=int(lot["lot_id"]),
                    client_order_id=lot[f"client_{stem}_id"],
                    model=lot.get("model_spec") or "UNKNOWN",
                    quality="legacy_lot_estimate",
                )
            )
            warnings.add(
                "Legacy residuals use lot average prices and lot timestamps. Exact fill chronology is unavailable."
            )
    # Exchange IDs preserve execution order even for opposite sides in the same millisecond.
    events.sort(
        key=lambda event: (
            event["ts_ms"],
            int(event["trade_id"]) if event["trade_id"].isdigit() else -1,
            0 if event["side"] == "BUY" else 1,
        )
    )
    inventory = deque()
    rows = []
    matches = []
    timeline = []
    realized = 0.0
    open_qty = 0.0
    open_cost = 0.0
    unmatched_sell_qty = 0.0
    for event in events:
        qty = event["qty"]
        if event["side"] == "BUY":
            row = dict(
                entry_trade_id=event["trade_id"],
                entry_client_id=event["client_order_id"],
                lot_id=event["lot_id"],
                model=event["model"],
                entry_time=utc_timestamp(event["ts_ms"]),
                entry_price=event["price"],
                entry_qty=qty,
                remaining_qty=qty,
                entry_fee=event["fee"],
                exit_qty=0.0,
                exit_value=0.0,
                exit_fees=0.0,
                realized_cashflow=0.0,
                quality=event["quality"],
                exits=[],
            )
            rows.append(row)
            inventory.append(row)
            open_qty += qty
            open_cost += qty * event["price"] + event["fee"]
        else:
            remaining = qty
            while remaining > 1e-9 and inventory:
                entry = inventory[0]
                matched = min(remaining, entry["remaining_qty"])
                entry_fee = entry["entry_fee"] * matched / entry["entry_qty"]
                exit_fee = event["fee"] * matched / qty
                entry_cost = matched * entry["entry_price"] + entry_fee
                cf = matched * event["price"] - exit_fee - entry_cost
                match = dict(
                    ts=utc_timestamp(event["ts_ms"]),
                    ts_ms=event["ts_ms"],
                    qty=matched,
                    price=event["price"],
                    client_order_id=event["client_order_id"],
                    trade_id=event["trade_id"],
                    entry_trade_id=entry["entry_trade_id"],
                    lot_id=entry["lot_id"],
                    entry_cost=entry_cost,
                    exit_fee=exit_fee,
                    cashflow=cf,
                    quality=event["quality"],
                )
                matches.append(match)
                entry["exits"].append(match)
                entry["remaining_qty"] -= matched
                entry["exit_qty"] += matched
                entry["exit_value"] += matched * event["price"]
                entry["exit_fees"] += exit_fee
                entry["realized_cashflow"] += cf
                if event["quality"] != "fill":
                    entry["quality"] = event["quality"]
                realized += cf
                open_qty -= matched
                open_cost -= entry_cost
                remaining -= matched
                if entry["remaining_qty"] <= 1e-9:
                    inventory.popleft()
            unmatched_sell_qty += max(0, remaining)
        timeline.append(
            dict(
                ts_ms=event["ts_ms"],
                realized_cashflow=realized,
                open_qty=max(0, open_qty),
                inventory_cost=max(0, open_cost),
            )
        )
    if unmatched_sell_qty > 1e-9:
        warnings.add(
            "Some sell quantity has no preceding entry evidence and is excluded from realized cashflow."
        )
    for row in rows:
        row["exit_price"] = (
            row["exit_value"] / row["exit_qty"] if row["exit_qty"] else None
        )
        row["status"] = (
            "CLOSED"
            if row["remaining_qty"] <= 1e-9
            else "PARTIAL" if row["exit_qty"] else "OPEN"
        )
    return dict(
        rows=rows,
        matches=matches,
        timeline=timeline,
        realized_cashflow=realized,
        open_qty=max(0, open_qty),
        inventory_cost=max(0, open_cost),
        unmatched_sell_qty=unmatched_sell_qty,
        warnings=sorted(warnings),
        first_event_ms=events[0]["ts_ms"] if events else None,
        cashflow_basis="FIFO sale proceeds less matched entry cost and entry/exit fees, before funding",
    )
