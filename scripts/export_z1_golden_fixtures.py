#!/usr/bin/env python3
"""Export deterministic Golden Parity Fixtures from live Python Plan Z1 math for Rust verification.

Generates `rust/fixtures/z1_golden_parity_v1.json` containing exact outputs of:
- `SymbolFilters` rounding & `compute_safe_order_qty`
- `within_spacing` boundary checks
- 1,000 realistic 1m OHLCV bars fed into:
  - `tf5m:spring_hooke_45_-0.5_0.6`
  - `atr_60_4.5_0.35_1.40`
  - `parkinson_60_3.8_0.16_1.40`
- `DynamicTpPolicy` (`net_dyn` and `fixed`) & TP sell price rounding
- `_resolve_target_buy_price` & `_percent_price_bounds`
"""

from __future__ import annotations

from decimal import Decimal
import json
import math
from pathlib import Path
import sys
from typing import Any

REPO_ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(REPO_ROOT / "python"))

from alpha_mining.live_z1.exchange_client import SymbolFilters, compute_safe_order_qty  # noqa: E402
from alpha_mining.strategy.lgb154 import (  # noqa: E402
    Bar,
    create_signal_provider,
    create_spacing_provider,
    create_tp_policy,
    within_spacing,
)


def _generate_deterministic_1m_bars(count: int = 1000) -> list[Bar]:
    """Generate deterministic 1m ETHUSDC bars spanning range, rally, waterfall, and mean-reversion."""
    base_ts = 1_796_200_200_000  # aligned on 5-minute UTC boundary (divisible by 300_000)
    assert base_ts % 300_000 == 0
    price = 1420.0
    bars: list[Bar] = []
    for i in range(count):
        if i < 200:
            # Choppy sideways range around 1420
            delta = 2.4 * math.sin(i * 0.23) + 1.1 * math.cos(i * 0.61)
            wick = 2.0 + 1.2 * abs(math.sin(i * 0.17))
        elif i < 420:
            # Strong upside rally (stretches Hooke spring above +0.6 -> PAUSED -1)
            delta = 0.95 + 1.8 * math.sin(i * 0.19)
            wick = 2.8 + 1.5 * abs(math.cos(i * 0.13))
        elif i < 650:
            # Sharp drop & waterfall (stretches Hooke spring below -0.5 -> ARMED +1)
            delta = -1.25 + 2.2 * math.sin(i * 0.29)
            wick = 4.5 + 2.5 * abs(math.sin(i * 0.31))
        else:
            # Mean reversion & oscillating recovery
            delta = 0.22 * math.sin(i * 0.07) + 3.1 * math.cos(i * 0.41)
            wick = 2.2 + 1.4 * abs(math.sin(i * 0.21))

        o = round(price, 2)
        c = round(max(1000.0, min(2000.0, o + delta)), 2)
        h = round(max(o, c) + wick * (0.4 + 0.6 * abs(math.sin(i * 0.37))), 2)
        l = round(max(950.0, min(o, c) - wick * (0.4 + 0.6 * abs(math.cos(i * 0.43)))), 2)
        v = round(120.0 + 85.0 * abs(math.sin(i * 0.11)), 3)
        open_ms = base_ts + i * 60_000
        bars.append(
            Bar(
                open_time_ms=open_ms,
                open=o,
                high=h,
                low=l,
                close=c,
                volume=v,
                close_time_ms=open_ms + 59_999,
            )
        )
        price = c
    return bars


def _resolve_target_buy_price(
    *,
    filters: SymbolFilters,
    bid: float,
    ask: float,
    spacing_pct: float,
    held_entries: list[float],
) -> Decimal:
    raw_maker_bid = min(Decimal(str(bid)), Decimal(str(ask)) - filters.tick_size)
    candidate = filters.round_price_down(raw_maker_bid)
    if candidate <= 0:
        return candidate
    sorted_entries = sorted((e for e in held_entries if e > 0.0), reverse=True)
    spacing_ratio = Decimal("1") + Decimal(str(spacing_pct)) / Decimal("100")
    for entry_p in sorted_entries:
        if within_spacing(float(candidate), entry_p, spacing_pct, float(filters.tick_size)):
            step_down = filters.round_price_down(Decimal(str(entry_p)) / spacing_ratio)
            while step_down > 0 and within_spacing(float(step_down), entry_p, spacing_pct, float(filters.tick_size)):
                step_down -= filters.tick_size
            if step_down < candidate:
                candidate = step_down
    return candidate


def _compute_tp_price(
    *,
    filters: SymbolFilters,
    tp_mode: str,
    avg_entry: Decimal,
    qty: Decimal,
    filled_buy_qty: Decimal,
    raw_buy_fee: Decimal,
    eff_tp_pct: float,
    tp_net_pct: Decimal,
    tp_fee_buffer_pct: Decimal,
    policy_exit_buf_pct: Decimal,
    bid: Decimal,
) -> Decimal:
    min_maker_sell = filters.round_price_down(bid) + filters.tick_size
    if tp_mode == "net_dyn":
        net_pct_d = Decimal(f"{eff_tp_pct:.5f}")
        cost_basis = avg_entry * qty
        buy_fee = (max(Decimal("0"), raw_buy_fee) * (qty / filled_buy_qty)) if filled_buy_qty > Decimal("1e-12") else Decimal("0")
        exit_buf = max(policy_exit_buf_pct, tp_fee_buffer_pct)
        profit = cost_basis * net_pct_d / Decimal("100")
        denom = qty * (Decimal("1") - exit_buf / Decimal("100"))
        target_tp = filters.round_price_up((cost_basis + profit + buy_fee) / denom)
        return max(target_tp, min_maker_sell)
    markup = Decimal("1") + (tp_net_pct + tp_fee_buffer_pct) / Decimal("100")
    target_tp = filters.round_price_up(avg_entry * markup)
    return max(target_tp, min_maker_sell)


def build_fixtures() -> dict[str, Any]:
    filters = SymbolFilters(
        symbol="ETHUSDC",
        tick_size=Decimal("0.01"),
        step_size=Decimal("0.001"),
        min_qty=Decimal("0.001"),
        min_notional=Decimal("20"),
        pct_up=Decimal("1.05"),
        pct_down=Decimal("0.95"),
        quote_asset="USDC",
    )

    sizing_cases = []
    for px in ("1000.00", "1315.58", "1431.10", "1670.64", "1999.99"):
        for auto_min, notional, base in (
            (True, "20.5", "0.012"),
            (True, "30.0", "0.012"),
            (False, "30.0", "0.012"),
            (False, "30.0", "0.031"),
        ):
            qty = compute_safe_order_qty(
                price=Decimal(px),
                filters=filters,
                base_qty=Decimal(base),
                min_notional_usdc=Decimal(notional),
                auto_min_notional=auto_min,
            )
            sizing_cases.append(
                {
                    "price": px,
                    "auto_min_notional": auto_min,
                    "min_notional_usdc": notional,
                    "base_qty": base,
                    "expected_qty": str(qty),
                }
            )

    spacing_guard_cases = []
    for a, b, pct in (
        ("1400.00", "1400.00", "0.50"),
        ("1400.00", "1406.99", "0.50"),
        ("1400.00", "1407.00", "0.50"),
        ("1400.00", "1407.01", "0.50"),
        ("1315.58", "1327.86", "0.93"),
        ("1315.58", "1327.86", "0.94"),
        ("1000.00", "1003.49", "0.35"),
        ("1000.00", "1003.50", "0.35"),
    ):
        spacing_guard_cases.append(
            {
                "a": a,
                "b": b,
                "spacing_pct": pct,
                "tick": "0.01",
                "expected_within": within_spacing(Decimal(a), Decimal(b), Decimal(pct), Decimal("0.01")),
            }
        )

    bars = _generate_deterministic_1m_bars(1000)
    hooke = create_signal_provider("tf5m:spring_hooke_45_-0.5_0.6")
    atr_sp = create_spacing_provider("atr_60_4.5_0.35_1.40")
    park_sp = create_spacing_provider("parkinson_60_3.8_0.16_1.40")

    bar_series = []
    for bar in bars:
        sig = hooke.on_closed_bar(bar)
        atr_sp.on_closed_bar(bar)
        park_sp.on_closed_bar(bar)
        bar_series.append(
            {
                "open_time_ms": bar.open_time_ms,
                "open": bar.open,
                "high": bar.high,
                "low": bar.low,
                "close": bar.close,
                "volume": bar.volume,
                "close_time_ms": bar.close_time_ms,
                "expected_hooke_5m": int(sig),
                "expected_atr_spacing_pct": round(float(atr_sp.current_spacing_pct(0.0)), 12),
                "expected_parkinson_spacing_pct": round(float(park_sp.current_spacing_pct(0.0)), 12),
            }
        )

    tp_policy = create_tp_policy("net_dyn")
    tp_cases = []
    for spacing_pct, inv_ratio, avg_entry, qty, filled_buy, buy_fee, bid, tp_mode in (
        (0.93, 0.191, "1327.86", "0.031", "0.031", "0.0000", "1328.10", "net_dyn"),
        (0.93, 0.191, "1327.86", "0.031", "0.031", "0.0206", "1328.10", "net_dyn"),
        (0.35, 0.0, "1400.00", "0.022", "0.022", "0.0154", "1400.20", "net_dyn"),
        (1.40, 0.85, "1250.50", "0.015", "0.030", "0.0188", "1265.00", "net_dyn"),
        (0.93, 0.50, "1327.86", "0.031", "0.031", "0.0000", "1430.98", "net_dyn"),
        (0.93, 0.191, "1327.86", "0.031", "0.031", "0.0000", "1328.10", "fixed"),
    ):
        eff_tp = float(tp_policy.target_net_pct(spacing_pct, inv_ratio)) if tp_mode == "net_dyn" else 1.5
        tp_px = _compute_tp_price(
            filters=filters,
            tp_mode=tp_mode,
            avg_entry=Decimal(avg_entry),
            qty=Decimal(qty),
            filled_buy_qty=Decimal(filled_buy),
            raw_buy_fee=Decimal(buy_fee),
            eff_tp_pct=eff_tp,
            tp_net_pct=Decimal("1.5"),
            tp_fee_buffer_pct=Decimal("0.05"),
            policy_exit_buf_pct=tp_policy.exit_fee_buffer_pct,
            bid=Decimal(bid),
        )
        tp_cases.append(
            {
                "tp_mode": tp_mode,
                "spacing_pct": spacing_pct,
                "inventory_ratio": inv_ratio,
                "avg_entry": avg_entry,
                "qty": qty,
                "filled_buy_qty": filled_buy,
                "raw_buy_fee": buy_fee,
                "tp_net_pct": "1.5",
                "tp_fee_buffer_pct": "0.05",
                "bid": bid,
                "expected_eff_tp_pct": round(eff_tp, 12),
                "expected_tp_price": str(tp_px),
            }
        )

    buy_target_cases = []
    for bid, ask, spacing_pct, held in (
        (1430.98, 1430.99, 0.93, []),
        (1430.98, 1430.99, 0.93, [1430.00, 1415.00]),
        (1320.00, 1320.01, 0.93, [1327.86, 1315.58, 1303.00]),
        (1310.00, 1310.05, 0.35, [1312.00, 1307.42, 1302.86]),
    ):
        target = _resolve_target_buy_price(
            filters=filters,
            bid=bid,
            ask=ask,
            spacing_pct=spacing_pct,
            held_entries=held,
        )
        buy_target_cases.append(
            {
                "bid": f"{bid:.2f}",
                "ask": f"{ask:.2f}",
                "spacing_pct": f"{spacing_pct:.2f}",
                "held_entries": [f"{e:.2f}" for e in held],
                "expected_target_buy_price": str(target),
            }
        )

    bounds_cases = []
    for mark in ("1000.00", "1431.10", "1999.50"):
        m = Decimal(mark)
        low = filters.round_price_up(m * filters.pct_down * Decimal("1.005"))
        high = filters.round_price_down(m * filters.pct_up * Decimal("0.995"))
        bounds_cases.append({"mark_price": mark, "expected_low": str(low), "expected_high": str(high)})

    return {
        "schema_version": "1.0",
        "generator": "scripts/export_z1_golden_fixtures.py",
        "symbol_filters": {
            "symbol": filters.symbol,
            "tick_size": str(filters.tick_size),
            "step_size": str(filters.step_size),
            "min_qty": str(filters.min_qty),
            "min_notional": str(filters.min_notional),
            "pct_up": str(filters.pct_up),
            "pct_down": str(filters.pct_down),
            "quote_asset": filters.quote_asset,
        },
        "sizing_cases": sizing_cases,
        "spacing_guard_cases": spacing_guard_cases,
        "bar_series": bar_series,
        "tp_cases": tp_cases,
        "buy_target_cases": buy_target_cases,
        "percent_price_bounds_cases": bounds_cases,
    }


def main() -> int:
    out_path = REPO_ROOT / "rust" / "fixtures" / "z1_golden_parity_v1.json"
    out_path.parent.mkdir(parents=True, exist_ok=True)
    payload = build_fixtures()
    out_path.write_text(json.dumps(payload, indent=2) + "\n", encoding="utf-8")
    signals = [b["expected_hooke_5m"] for b in payload["bar_series"]]
    print(
        f"Wrote {out_path} ({out_path.stat().st_size:,} bytes) | "
        f"bars={len(signals)} (+1={signals.count(1)}, -1={signals.count(-1)}, 0={signals.count(0)})"
    )
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
