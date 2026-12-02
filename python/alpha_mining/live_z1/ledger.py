"""Durable isolated SQLite ledger for Plan Z1 (`B-218` · `ETHUSDC`).

Tracks ONLY lots and orders owned by this bot (`clientOrderId` prefixed with `Z1B218`).
Provides trade_id idempotency, thread-safe state updates, and restart reconciliation.
"""

from __future__ import annotations

from datetime import datetime, timezone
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
                    side TEXT NOT NULL,
                    qty REAL NOT NULL,
                    price REAL NOT NULL,
                    commission REAL NOT NULL,
                    realized_pnl REAL NOT NULL,
                    recorded_utc TEXT NOT NULL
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
            self._conn.execute("INSERT OR IGNORE INTO meta(key, value) VALUES('next_seq', '1')")
            self._conn.commit()

    def next_client_id(self, suffix: str) -> str:
        with self._lock:
            row = self._conn.execute("SELECT value FROM meta WHERE key='next_seq'").fetchone()
            seq = int(row["value"]) if row else 1
            self._conn.execute("UPDATE meta SET value=? WHERE key='next_seq'", (str(seq + 1),))
            self._conn.commit()
            return f"{self.bot_prefix}_{seq:06d}_{suffix}"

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

    def mark_tp_filled(
        self,
        lot_id: int,
        *,
        filled_sell_qty: float,
        avg_exit_price: float,
        sell_fee_usd: float = 0.0,
    ) -> None:
        now = _utc_now()
        with self._lock:
            row = self._conn.execute(
                "SELECT filled_buy_qty, avg_entry_price, buy_fee_usd FROM lots WHERE lot_id=?",
                (int(lot_id),),
            ).fetchone()
            if not row:
                return
            entry_p = float(row["avg_entry_price"] or 0.0)
            buy_fee = float(row["buy_fee_usd"] or 0.0)
            gross = (float(avg_exit_price) - entry_p) * float(filled_sell_qty)
            net = gross - buy_fee - float(sell_fee_usd)
            self._conn.execute(
                """
                UPDATE lots
                SET filled_sell_qty=?, avg_exit_price=?, sell_fee_usd=?, realized_pnl_usd=?,
                    status='CLOSED', updated_utc=?
                WHERE lot_id=?
                """,
                (float(filled_sell_qty), float(avg_exit_price), float(sell_fee_usd), net, now, int(lot_id)),
            )
            self._conn.commit()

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
    ) -> bool:
        """Record trade idempotently; returns True if newly inserted."""
        now = _utc_now()
        with self._lock:
            cur = self._conn.execute(
                """
                INSERT OR IGNORE INTO seen_trades(
                    trade_id, order_id, side, qty, price, commission, realized_pnl, recorded_utc
                ) VALUES(?,?,?,?,?,?,?,?)
                """,
                (str(trade_id), str(order_id), side.upper(), float(qty), float(price), float(commission), float(realized_pnl), now),
            )
            self._conn.commit()
            return cur.rowcount > 0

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
