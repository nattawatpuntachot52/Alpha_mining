"""Durable isolated SQLite ledger for Plan Z1 (`B-218` · `ETHUSDC`).

Tracks ONLY lots and orders owned by this bot (`clientOrderId` prefixed with `Z1B218`).
Provides trade_id idempotency, thread-safe state updates, and restart reconciliation.
"""

from __future__ import annotations

from datetime import datetime, timezone
import json
import math
from pathlib import Path
import sqlite3
import threading
from typing import Any


def _utc_now() -> str:
    return datetime.now(timezone.utc).replace(microsecond=0).isoformat().replace("+00:00", "Z")


class Z1Ledger:
    """Self-contained SQLite ledger holding bot lots, trade fills, and operator event logs."""

    def __init__(self, db_path: Path, *, bot_prefix: str = "Z1B218") -> None:
        self.db_path = Path(db_path)
        self.db_path.parent.mkdir(parents=True, exist_ok=True)
        self.bot_prefix = bot_prefix
        self._lock = threading.RLock()
        self._conn = sqlite3.connect(str(self.db_path), check_same_thread=False)
        self._conn.row_factory = sqlite3.Row
        self._init_schema()

    def close(self) -> None:
        with self._lock:
            self._conn.close()

    def _init_schema(self) -> None:
        with self._lock:
            self._conn.executescript(
                """
                PRAGMA journal_mode=WAL;
                CREATE TABLE IF NOT EXISTS meta (
                    key TEXT PRIMARY KEY,
                    value TEXT NOT NULL
                );
                CREATE TABLE IF NOT EXISTS lots (
                    lot_id INTEGER PRIMARY KEY AUTOINCREMENT,
                    client_buy_id TEXT UNIQUE NOT NULL,
                    buy_order_id TEXT DEFAULT '',
                    target_buy_price REAL NOT NULL,
                    target_qty REAL NOT NULL,
                    avg_entry_price REAL DEFAULT 0.0,
                    filled_buy_qty REAL DEFAULT 0.0,
                    buy_fee_usd REAL DEFAULT 0.0,
                    tp_price REAL DEFAULT 0.0,
                    client_sell_id TEXT DEFAULT '',
                    sell_order_id TEXT DEFAULT '',
                    filled_sell_qty REAL DEFAULT 0.0,
                    avg_exit_price REAL DEFAULT 0.0,
                    sell_fee_usd REAL DEFAULT 0.0,
                    realized_pnl_usd REAL DEFAULT 0.0,
                    status TEXT NOT NULL,
                    created_utc TEXT NOT NULL,
                    updated_utc TEXT NOT NULL
                );
                CREATE TABLE IF NOT EXISTS seen_trades (
                    trade_id TEXT PRIMARY KEY,
                    order_id TEXT NOT NULL,
                    client_order_id TEXT DEFAULT '',
                    lot_id INTEGER DEFAULT 0,
                    side TEXT NOT NULL,
                    qty REAL NOT NULL,
                    price REAL NOT NULL,
                    quote_qty REAL DEFAULT 0.0,
                    commission REAL NOT NULL,
                    realized_pnl REAL NOT NULL,
                    is_maker INTEGER DEFAULT 1,
                    trade_time_ms INTEGER DEFAULT 0,
                    recorded_utc TEXT NOT NULL
                );
                CREATE TABLE IF NOT EXISTS equity_snapshots (
                    snap_id INTEGER PRIMARY KEY AUTOINCREMENT,
                    ts_ms INTEGER NOT NULL,
                    ts_utc TEXT NOT NULL,
                    eth_price REAL NOT NULL,
                    bot_realized_cf REAL NOT NULL,
                    bot_unrealized_pnl REAL NOT NULL,
                    bot_equity_delta REAL NOT NULL,
                    open_qty REAL NOT NULL,
                    pending_buy_qty REAL NOT NULL,
                    inventory_cost_usd REAL NOT NULL,
                    pending_buy_usd REAL NOT NULL,
                    cap_usd REAL NOT NULL
                );
                CREATE TABLE IF NOT EXISTS events (
                    event_id INTEGER PRIMARY KEY AUTOINCREMENT,
                    ts_utc TEXT NOT NULL,
                    level TEXT NOT NULL,
                    code TEXT NOT NULL,
                    message TEXT NOT NULL
                );
                """
            )
            existing_cols = {
                str(r["name"]) for r in self._conn.execute("PRAGMA table_info(seen_trades)").fetchall()
            }
            for col_name, col_ddl in (
                ("client_order_id", "TEXT DEFAULT ''"),
                ("lot_id", "INTEGER DEFAULT 0"),
                ("quote_qty", "REAL DEFAULT 0.0"),
                ("is_maker", "INTEGER DEFAULT 1"),
                ("trade_time_ms", "INTEGER DEFAULT 0"),
            ):
                if col_name not in existing_cols:
                    self._conn.execute(f"ALTER TABLE seen_trades ADD COLUMN {col_name} {col_ddl}")
            self._conn.execute("INSERT OR IGNORE INTO meta(key, value) VALUES('next_seq', '1')")
            self._conn.commit()

    def next_client_id(self, suffix: str) -> str:
        with self._lock:
            row = self._conn.execute("SELECT value FROM meta WHERE key='next_seq'").fetchone()
            seq = int(row["value"]) if row else 1
            self._conn.execute("UPDATE meta SET value=? WHERE key='next_seq'", (str(seq + 1),))
            self._conn.commit()
            return f"{self.bot_prefix}_{seq:06d}_{suffix}"

    def get_meta(self, key: str, default: str = "") -> str:
        with self._lock:
            row = self._conn.execute("SELECT value FROM meta WHERE key=?", (str(key),)).fetchone()
            return str(row["value"]) if row is not None else default

    def set_meta(self, key: str, value: str) -> None:
        with self._lock:
            self._conn.execute(
                "INSERT INTO meta(key, value) VALUES(?, ?) ON CONFLICT(key) DO UPDATE SET value=excluded.value",
                (str(key), str(value)),
            )
            self._conn.commit()

    def get_early_exit_lots(self) -> dict[int, float]:
        raw = self.get_meta("early_exit_lots", "{}")
        try:
            parsed = json.loads(raw or "{}")
            if not isinstance(parsed, dict):
                return {}
            out: dict[int, float] = {}
            for k, v in parsed.items():
                try:
                    lid = int(k)
                    pct = float(v)
                except (TypeError, ValueError):
                    continue
                if lid > 0 and math.isfinite(pct) and pct >= 0.0:
                    out[lid] = pct
            return out
        except json.JSONDecodeError:
            return {}

    def set_early_exit_lots(self, lot_ids: list[int], min_profit_pct: float = 0.05) -> dict[int, float]:
        pct = max(0.02, float(min_profit_pct))
        if not math.isfinite(pct):
            raise ValueError("min_profit_pct must be finite")
        with self._lock:
            cur = self.get_early_exit_lots()
            for lid in lot_ids:
                if int(lid) > 0:
                    cur[int(lid)] = pct
            self.set_meta("early_exit_lots", json.dumps({str(k): v for k, v in sorted(cur.items())}))
            return cur

    def clear_early_exit_lot(self, lot_id: int) -> None:
        with self._lock:
            cur = self.get_early_exit_lots()
            if int(lot_id) in cur:
                cur.pop(int(lot_id), None)
                self.set_meta("early_exit_lots", json.dumps({str(k): v for k, v in sorted(cur.items())}))

    def log_event(self, code: str, message: str, *, level: str = "INFO") -> None:
        now = _utc_now()
        with self._lock:
            self._conn.execute(
                "INSERT INTO events(ts_utc, level, code, message) VALUES(?,?,?,?)",
                (now, level, code, message),
            )
            self._conn.execute(
                "DELETE FROM events WHERE event_id NOT IN (SELECT event_id FROM events ORDER BY event_id DESC LIMIT 250)"
            )
            self._conn.commit()

    def create_buy_lot(
        self,
        *,
        client_buy_id: str,
        buy_order_id: str,
        price: float,
        qty: float,
    ) -> int:
        now = _utc_now()
        with self._lock:
            cur = self._conn.execute(
                """
                INSERT INTO lots(
                    client_buy_id, buy_order_id, target_buy_price, target_qty,
                    status, created_utc, updated_utc
                ) VALUES(?,?,?,?, 'OPEN_BUY', ?, ?)
                """,
                (client_buy_id, str(buy_order_id), float(price), float(qty), now, now),
            )
            self._conn.commit()
            return int(cur.lastrowid)

    def update_buy_order_id(self, lot_id: int, buy_order_id: str) -> None:
        now = _utc_now()
        with self._lock:
            self._conn.execute(
                "UPDATE lots SET buy_order_id=?, updated_utc=? WHERE lot_id=?",
                (str(buy_order_id), now, int(lot_id)),
            )
            self._conn.commit()

    def adopt_orphan_buy_lot(
        self,
        *,
        client_buy_id: str,
        buy_order_id: str,
        price: float,
        qty: float,
    ) -> int | None:
        """Idempotently adopt an exchange-side bot BUY order absent from local SQLite."""
        now = _utc_now()
        with self._lock:
            cur = self._conn.execute(
                """
                INSERT OR IGNORE INTO lots(
                    client_buy_id, buy_order_id, target_buy_price, target_qty,
                    status, created_utc, updated_utc
                ) VALUES(?,?,?,?, 'OPEN_BUY', ?, ?)
                """,
                (str(client_buy_id), str(buy_order_id), float(price), float(qty), now, now),
            )
            self._conn.commit()
            return int(cur.lastrowid) if cur.rowcount > 0 else None

    def get_lot(self, lot_id: int) -> dict[str, Any] | None:
        with self._lock:
            row = self._conn.execute("SELECT * FROM lots WHERE lot_id=?", (int(lot_id),)).fetchone()
            return dict(row) if row is not None else None

    def find_lot_by_client_buy_id(self, client_buy_id: str) -> dict[str, Any] | None:
        with self._lock:
            row = self._conn.execute(
                "SELECT * FROM lots WHERE client_buy_id=?", (str(client_buy_id),)
            ).fetchone()
            return dict(row) if row is not None else None

    def mark_buy_filled(
        self,
        lot_id: int,
        *,
        filled_qty: float,
        avg_price: float,
        buy_fee_usd: float = 0.0,
        status: str = "HOLDING",
    ) -> None:
        now = _utc_now()
        with self._lock:
            self._conn.execute(
                """
                UPDATE lots
                SET filled_buy_qty=?, avg_entry_price=?, buy_fee_usd=?, status=?, updated_utc=?
                WHERE lot_id=?
                """,
                (float(filled_qty), float(avg_price), float(buy_fee_usd), status, now, int(lot_id)),
            )
            self._conn.commit()

    def mark_buy_canceled(self, lot_id: int) -> None:
        now = _utc_now()
        with self._lock:
            row = self._conn.execute("SELECT filled_buy_qty FROM lots WHERE lot_id=?", (int(lot_id),)).fetchone()
            new_status = "HOLDING" if (row and float(row["filled_buy_qty"]) > 1e-9) else "CANCELED"
            self._conn.execute(
                "UPDATE lots SET status=?, updated_utc=? WHERE lot_id=?",
                (new_status, now, int(lot_id)),
            )
            self._conn.commit()

    def attach_tp_order(
        self,
        lot_id: int,
        *,
        client_sell_id: str,
        sell_order_id: str,
        tp_price: float,
    ) -> None:
        now = _utc_now()
        with self._lock:
            self._conn.execute(
                """
                UPDATE lots
                SET client_sell_id=?, sell_order_id=?, tp_price=?, status='OPEN_TP', updated_utc=?
                WHERE lot_id=?
                """,
                (client_sell_id, str(sell_order_id), float(tp_price), now, int(lot_id)),
            )
            self._conn.commit()

    def clear_tp_order(self, lot_id: int) -> None:
        now = _utc_now()
        with self._lock:
            self._conn.execute(
                "UPDATE lots SET client_sell_id='', sell_order_id='', status='HOLDING', updated_utc=? WHERE lot_id=?",
                (now, int(lot_id)),
            )
            self._conn.commit()

    def record_tp_partial_and_clear(
        self,
        lot_id: int,
        *,
        filled_sell_qty: float,
        avg_exit_price: float,
        sell_fee_usd: float = 0.0,
    ) -> None:
        """Accumulate a partial TP fill while returning the remaining unsold qty to HOLDING."""
        now = _utc_now()
        add_qty = max(0.0, float(filled_sell_qty))
        add_px = max(0.0, float(avg_exit_price))
        add_fee = float(sell_fee_usd)
        with self._lock:
            row = self._conn.execute(
                "SELECT filled_sell_qty, avg_exit_price, sell_fee_usd FROM lots WHERE lot_id=?",
                (int(lot_id),),
            ).fetchone()
            if not row:
                return
            prev_qty = max(0.0, float(row["filled_sell_qty"] or 0.0))
            prev_px = max(0.0, float(row["avg_exit_price"] or 0.0))
            prev_fee = float(row["sell_fee_usd"] or 0.0)
            total_qty = prev_qty + add_qty
            weighted_px = (
                ((prev_qty * prev_px) + (add_qty * add_px)) / total_qty
                if total_qty > 1e-12
                else prev_px
            )
            total_fee = prev_fee + add_fee
            self._conn.execute(
                """
                UPDATE lots
                SET filled_sell_qty=?, avg_exit_price=?, sell_fee_usd=?,
                    client_sell_id='', sell_order_id='', status='HOLDING', updated_utc=?
                WHERE lot_id=?
                """,
                (total_qty, weighted_px, total_fee, now, int(lot_id)),
            )
            self._conn.commit()

    def mark_tp_filled(
        self,
        lot_id: int,
        *,
        filled_sell_qty: float,
        avg_exit_price: float,
        sell_fee_usd: float = 0.0,
    ) -> None:
        now = _utc_now()
        add_qty = max(0.0, float(filled_sell_qty))
        add_px = max(0.0, float(avg_exit_price))
        add_fee = float(sell_fee_usd)
        with self._lock:
            row = self._conn.execute(
                """
                SELECT filled_buy_qty, avg_entry_price, buy_fee_usd,
                       filled_sell_qty, avg_exit_price, sell_fee_usd
                FROM lots WHERE lot_id=?
                """,
                (int(lot_id),),
            ).fetchone()
            if not row:
                return
            entry_p = float(row["avg_entry_price"] or 0.0)
            buy_fee = float(row["buy_fee_usd"] or 0.0)
            prev_sell_qty = max(0.0, float(row["filled_sell_qty"] or 0.0))
            prev_exit_px = max(0.0, float(row["avg_exit_price"] or 0.0))
            prev_sell_fee = float(row["sell_fee_usd"] or 0.0)
            total_sell_qty = prev_sell_qty + add_qty
            weighted_exit = (
                ((prev_sell_qty * prev_exit_px) + (add_qty * add_px)) / total_sell_qty
                if total_sell_qty > 1e-12
                else add_px
            )
            total_sell_fee = prev_sell_fee + add_fee
            gross = (weighted_exit - entry_p) * total_sell_qty
            net = gross - buy_fee - total_sell_fee
            self._conn.execute(
                """
                UPDATE lots
                SET filled_sell_qty=?, avg_exit_price=?, sell_fee_usd=?, realized_pnl_usd=?,
                    status='CLOSED', updated_utc=?
                WHERE lot_id=?
                """,
                (total_sell_qty, weighted_exit, total_sell_fee, net, now, int(lot_id)),
            )
            self._conn.commit()
            self.clear_early_exit_lot(lot_id)

    def record_trade_once(
        self,
        *,
        trade_id: str,
        order_id: str,
        side: str,
        qty: float,
        price: float,
        commission: float,
        realized_pnl: float,
        client_order_id: str = "",
        lot_id: int = 0,
        is_maker: bool = True,
        trade_time_ms: int = 0,
    ) -> bool:
        """Record trade idempotently; returns True if newly inserted."""
        now = _utc_now()
        q_val = float(qty) * float(price)
        with self._lock:
            cur = self._conn.execute(
                """
                INSERT OR IGNORE INTO seen_trades(
                    trade_id, order_id, client_order_id, lot_id, side, qty, price,
                    quote_qty, commission, realized_pnl, is_maker, trade_time_ms, recorded_utc
                ) VALUES(?,?,?,?,?,?,?,?,?,?,?,?,?)
                """,
                (
                    str(trade_id),
                    str(order_id),
                    str(client_order_id),
                    int(lot_id),
                    side.upper(),
                    float(qty),
                    float(price),
                    q_val,
                    float(commission),
                    float(realized_pnl),
                    1 if is_maker else 0,
                    int(trade_time_ms),
                    now,
                ),
            )
            self._conn.commit()
            return cur.rowcount > 0

    def list_matched_trades(self, limit: int = 120) -> list[dict[str, Any]]:
        with self._lock:
            rows = self._conn.execute(
                """
                SELECT trade_id, order_id, client_order_id, lot_id, side, qty, price,
                       quote_qty, commission, realized_pnl, is_maker, trade_time_ms, recorded_utc
                FROM seen_trades
                ORDER BY CASE WHEN trade_time_ms > 0 THEN trade_time_ms ELSE 0 END DESC, rowid DESC
                LIMIT ?
                """,
                (int(limit),),
            ).fetchall()
            return [dict(r) for r in rows]

    def list_lots(self, statuses: tuple[str, ...] | None = None) -> list[dict[str, Any]]:
        with self._lock:
            if statuses:
                ph = ",".join("?" for _ in statuses)
                rows = self._conn.execute(
                    f"SELECT * FROM lots WHERE status IN ({ph}) ORDER BY lot_id DESC",
                    statuses,
                ).fetchall()
            else:
                rows = self._conn.execute("SELECT * FROM lots ORDER BY lot_id DESC").fetchall()
            return [dict(r) for r in rows]

    def recent_events(self, limit: int = 80) -> list[dict[str, Any]]:
        with self._lock:
            rows = self._conn.execute(
                "SELECT ts_utc, level, code, message FROM events ORDER BY event_id DESC LIMIT ?",
                (int(limit),),
            ).fetchall()
            return [dict(r) for r in rows]

    def summary(self, current_price: float = 0.0) -> dict[str, Any]:
        with self._lock:
            lots = self.list_lots()
            open_qty = 0.0
            pending_buy_qty = 0.0
            unr_pnl = 0.0
            realized_cf = 0.0
            closed_count = 0
            open_buy_count = 0
            open_tp_count = 0
            holding_count = 0
            for l in lots:
                st = l["status"]
                if st == "OPEN_BUY":
                    pending_buy_qty += float(l["target_qty"])
                    open_buy_count += 1
                elif st in ("HOLDING", "OPEN_TP"):
                    rem = max(0.0, float(l["filled_buy_qty"]) - float(l["filled_sell_qty"]))
                    open_qty += rem
                    if current_price > 0 and float(l["avg_entry_price"]) > 0:
                        unr_pnl += (current_price - float(l["avg_entry_price"])) * rem
                    if st == "OPEN_TP":
                        open_tp_count += 1
                    else:
                        holding_count += 1
                elif st == "CLOSED":
                    closed_count += 1
                    realized_cf += float(l["realized_pnl_usd"])
            return {
                "bot_open_qty": round(open_qty, 6),
                "bot_pending_buy_qty": round(pending_buy_qty, 6),
                "bot_committed_qty": round(open_qty + pending_buy_qty, 6),
                "bot_unrealized_pnl": round(unr_pnl, 4),
                "bot_realized_cashflow": round(realized_cf, 4),
                "closed_trades": closed_count,
                "open_buy_orders": open_buy_count,
                "open_tp_orders": open_tp_count,
                "holding_lots": holding_count,
            }

    def record_equity_snapshot(
        self,
        *,
        ts_ms: int,
        eth_price: float,
        max_open_qty: float,
        zone_low: float,
        zone_high: float,
        min_interval_ms: int = 30_000,
        force: bool = False,
    ) -> bool:
        """Record periodic MTM + ETH benchmark + capital utilization point for rolling analytics."""
        if eth_price <= 0 or not math.isfinite(eth_price):
            return False
        with self._lock:
            last = self._conn.execute(
                "SELECT ts_ms, eth_price FROM equity_snapshots ORDER BY snap_id DESC LIMIT 1"
            ).fetchone()
            if not force and last is not None:
                dt = int(ts_ms) - int(last["ts_ms"])
                prev_px = float(last["eth_price"] or eth_price)
                px_move = abs(eth_price - prev_px) / max(1e-9, prev_px)
                if dt < int(min_interval_ms) and px_move < 0.0025:
                    return False

            lots = self.list_lots()
            open_qty = 0.0
            pending_buy_qty = 0.0
            inv_cost_usd = 0.0
            pending_buy_usd = 0.0
            unr_pnl = 0.0
            realized_cf = 0.0
            for l in lots:
                st = l["status"]
                if st == "OPEN_BUY":
                    q = float(l["target_qty"])
                    pending_buy_qty += q
                    pending_buy_usd += q * float(l["target_buy_price"])
                elif st in ("HOLDING", "OPEN_TP"):
                    rem = max(0.0, float(l["filled_buy_qty"]) - float(l["filled_sell_qty"]))
                    entry = float(l["avg_entry_price"] or 0.0)
                    open_qty += rem
                    inv_cost_usd += rem * entry
                    if entry > 0:
                        unr_pnl += (eth_price - entry) * rem
                elif st == "CLOSED":
                    realized_cf += float(l["realized_pnl_usd"])

            cap_usd = max(1.0, float(max_open_qty) * ((float(zone_low) + float(zone_high)) / 2.0))
            ts_utc = datetime.fromtimestamp(ts_ms / 1000.0, tz=timezone.utc).replace(microsecond=0).isoformat().replace("+00:00", "Z")
            self._conn.execute(
                """
                INSERT INTO equity_snapshots(
                    ts_ms, ts_utc, eth_price, bot_realized_cf, bot_unrealized_pnl, bot_equity_delta,
                    open_qty, pending_buy_qty, inventory_cost_usd, pending_buy_usd, cap_usd
                ) VALUES(?,?,?,?,?,?,?,?,?,?,?)
                """,
                (
                    int(ts_ms),
                    ts_utc,
                    float(eth_price),
                    realized_cf,
                    unr_pnl,
                    realized_cf + unr_pnl,
                    open_qty,
                    pending_buy_qty,
                    inv_cost_usd,
                    pending_buy_usd,
                    cap_usd,
                ),
            )
            self._conn.execute(
                "DELETE FROM equity_snapshots WHERE snap_id NOT IN (SELECT snap_id FROM equity_snapshots ORDER BY ts_ms DESC, snap_id DESC LIMIT 5000)"
            )
            self._conn.commit()
            return True

    def analytics(
        self,
        *,
        current_price: float,
        max_open_qty: float,
        zone_low: float,
        zone_high: float,
    ) -> dict[str, Any]:
        """Compute Beta-dashboard analytics directly from real SQLite lots, fills, and snapshots."""
        with self._lock:
            lots = self._conn.execute("SELECT * FROM lots ORDER BY lot_id ASC").fetchall()
            trades = self._conn.execute("SELECT * FROM seen_trades ORDER BY rowid ASC").fetchall()
            snaps = self._conn.execute(
                """
                SELECT * FROM (
                    SELECT * FROM equity_snapshots ORDER BY ts_ms DESC, snap_id DESC LIMIT 720
                ) ORDER BY ts_ms ASC, snap_id ASC
                """
            ).fetchall()

            cap_base_usd = max(1.0, float(max_open_qty) * ((float(zone_low) + float(zone_high)) / 2.0))

            # 1) Weekly & Accumulated Realized CF from real CLOSED lots
            weekly_map: dict[str, dict[str, Any]] = {}
            acc_series: list[dict[str, Any]] = []
            cum_cf = 0.0
            inv_cost_usd = 0.0
            pending_buy_usd = 0.0
            open_qty = 0.0
            pending_buy_qty = 0.0

            for r in lots:
                l = dict(r)
                st = l["status"]
                if st == "OPEN_BUY":
                    q = float(l["target_qty"])
                    pending_buy_qty += q
                    pending_buy_usd += q * float(l["target_buy_price"])
                elif st in ("HOLDING", "OPEN_TP"):
                    rem = max(0.0, float(l["filled_buy_qty"]) - float(l["filled_sell_qty"]))
                    open_qty += rem
                    inv_cost_usd += rem * float(l["avg_entry_price"] or 0.0)
                elif st == "CLOSED":
                    pnl = float(l["realized_pnl_usd"] or 0.0)
                    cum_cf += pnl
                    ts_str = str(l["updated_utc"] or _utc_now())
                    try:
                        dt = datetime.fromisoformat(ts_str.replace("Z", "+00:00"))
                        iso = dt.isocalendar()
                        wk = f"{iso.year}-W{iso.week:02d}"
                    except ValueError:
                        wk = ts_str[:10]
                    wrow = weekly_map.setdefault(wk, {"week": wk, "net_cf": 0.0, "trades": 0, "volume_usdc": 0.0})
                    wrow["net_cf"] += pnl
                    wrow["trades"] += 1
                    wrow["volume_usdc"] += (
                        float(l["filled_buy_qty"] or 0.0) * float(l["avg_entry_price"] or 0.0)
                        + float(l["filled_sell_qty"] or 0.0) * float(l["avg_exit_price"] or 0.0)
                    )
                    acc_series.append(
                        {
                            "ts": ts_str,
                            "lot_id": int(l["lot_id"]),
                            "pnl": round(pnl, 4),
                            "cum_cf": round(cum_cf, 4),
                        }
                    )

            weekly_list = [
                {
                    "week": k,
                    "net_cf": round(v["net_cf"], 4),
                    "trades": v["trades"],
                    "volume_usdc": round(v["volume_usdc"], 2),
                }
                for k, v in sorted(weekly_map.items())
            ]
            weekly_mean_cf = round(sum(w["net_cf"] for w in weekly_list) / len(weekly_list), 4) if weekly_list else 0.0

            # 2) Executed Trading Volume from real Binance seen_trades
            buy_vol_eth = 0.0
            sell_vol_eth = 0.0
            buy_turn_usdc = 0.0
            sell_turn_usdc = 0.0
            total_fees = 0.0
            maker_count = 0
            for t in trades:
                qty = float(t["qty"] or 0.0)
                px = float(t["price"] or 0.0)
                turn = float(t["quote_qty"] or (qty * px))
                side = str(t["side"] or "").upper()
                if side == "BUY":
                    buy_vol_eth += qty
                    buy_turn_usdc += turn
                elif side == "SELL":
                    sell_vol_eth += qty
                    sell_turn_usdc += turn
                total_fees += float(t["commission"] or 0.0)
                if int(t["is_maker"] if "is_maker" in t.keys() else 1) == 1:
                    maker_count += 1

            # 3) Equity vs ETH Benchmark + Rolling Beta & Correlation
            eq_series: list[dict[str, Any]] = []
            bot_rets: list[float] = []
            eth_rets: list[float] = []
            if snaps:
                eth0 = max(1e-9, float(snaps[0]["eth_price"]))
                prev_bot_eq = cap_base_usd + float(snaps[0]["bot_equity_delta"])
                prev_eth = eth0
                for idx, s in enumerate(snaps):
                    eth_px = float(s["eth_price"])
                    bot_eq = cap_base_usd + float(s["bot_equity_delta"])
                    bot_ret_pct = (bot_eq / cap_base_usd - 1.0) * 100.0
                    eth_ret_pct = (eth_px / eth0 - 1.0) * 100.0
                    cap_usd = max(1.0, float(s["cap_usd"]))
                    util_pct = (float(s["inventory_cost_usd"]) + float(s["pending_buy_usd"])) / cap_usd * 100.0
                    eq_series.append(
                        {
                            "ts": str(s["ts_utc"]),
                            "bot_ret_pct": round(bot_ret_pct, 4),
                            "eth_ret_pct": round(eth_ret_pct, 4),
                            "cap_util_pct": round(util_pct, 2),
                            "inventory_cost_usd": round(float(s["inventory_cost_usd"]), 2),
                            "pending_buy_usd": round(float(s["pending_buy_usd"]), 2),
                            "open_qty": round(float(s["open_qty"]), 4),
                            "eth_price": round(eth_px, 2),
                        }
                    )
                    if idx > 0 and prev_bot_eq > 0 and prev_eth > 0:
                        bot_rets.append((bot_eq - prev_bot_eq) / prev_bot_eq)
                        eth_rets.append((eth_px - prev_eth) / prev_eth)
                    prev_bot_eq = bot_eq
                    prev_eth = eth_px

            beta_vs_eth = 0.0
            corr_vs_eth = 0.0
            if len(bot_rets) >= 2:
                n = len(bot_rets)
                mb = sum(bot_rets) / n
                me = sum(eth_rets) / n
                cov = sum((bot_rets[i] - mb) * (eth_rets[i] - me) for i in range(n))
                var_e = sum((eth_rets[i] - me) ** 2 for i in range(n))
                var_b = sum((bot_rets[i] - mb) ** 2 for i in range(n))
                if var_e > 1e-18:
                    beta_vs_eth = cov / var_e
                if var_e > 1e-18 and var_b > 1e-18:
                    corr_vs_eth = cov / math.sqrt(var_e * var_b)

            inst_beta = (open_qty * current_price / cap_base_usd) if current_price > 0 else 0.0
            qty_util_pct = ((open_qty + pending_buy_qty) / max(1e-9, float(max_open_qty))) * 100.0
            cost_util_pct = ((inv_cost_usd + pending_buy_usd) / cap_base_usd) * 100.0

            return {
                "capital_base_usd": round(cap_base_usd, 2),
                "weekly_realized_cf": weekly_list,
                "weekly_mean_cf": weekly_mean_cf,
                "accumulated_cf_series": acc_series,
                "equity_vs_eth_series": eq_series,
                "capital_utilization": {
                    "inventory_cost_usd": round(inv_cost_usd, 2),
                    "pending_buy_usd": round(pending_buy_usd, 2),
                    "total_committed_usd": round(inv_cost_usd + pending_buy_usd, 2),
                    "allocated_cap_usd": round(cap_base_usd, 2),
                    "qty_util_pct": round(qty_util_pct, 2),
                    "cost_util_pct": round(cost_util_pct, 2),
                    "open_qty": round(open_qty, 6),
                    "pending_buy_qty": round(pending_buy_qty, 6),
                },
                "executed_volume": {
                    "buy_volume_eth": round(buy_vol_eth, 6),
                    "sell_volume_eth": round(sell_vol_eth, 6),
                    "total_volume_eth": round(buy_vol_eth + sell_vol_eth, 6),
                    "buy_turnover_usdc": round(buy_turn_usdc, 2),
                    "sell_turnover_usdc": round(sell_turn_usdc, 2),
                    "total_turnover_usdc": round(buy_turn_usdc + sell_turn_usdc, 2),
                    "total_fees_usdc": round(total_fees, 6),
                    "matched_trade_count": len(trades),
                    "maker_trade_count": maker_count,
                },
                "beta": {
                    "realized_beta_vs_eth": round(beta_vs_eth, 4),
                    "corr_vs_eth": round(corr_vs_eth, 4),
                    "instant_exposure_beta": round(inst_beta, 4),
                    "sample_count": len(eq_series),
                },
            }
