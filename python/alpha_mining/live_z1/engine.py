"""Plan Z1 live engine using the B-206 Hooke spring 5m signal with MANAGED_ONLY isolation."""

from __future__ import annotations

from concurrent.futures import ThreadPoolExecutor
from dataclasses import dataclass, field
from datetime import datetime, timezone
from decimal import Decimal
import json
import math
import re
import threading
import time
from typing import Any, Callable

from ..strategy.lgb154 import (
    Bar,
    DynamicTpPolicy,
    SignalProvider,
    SpacingProvider,
    create_signal_provider,
    create_spacing_provider,
    create_tp_policy,
    within_spacing,
)
from .exchange_client import BinanceApiError, BinanceUmClient, SymbolFilters, compute_safe_order_qty
from .ledger import Z1Ledger
from .margin_guardian import MarginGuardian


@dataclass
class Z1BotConfig:
    """Plan Z1 grid configuration aligned with B-206 (Hooke 5m signal, ATR dynamic spacing, net_dyn TP)."""

    symbol: str = "ETHUSDC"
    zone_high: float = 2000.0
    zone_low: float = 1000.0
    max_open_qty: float = 0.20
    base_order_qty: float = 0.012
    auto_min_notional: bool = True
    min_notional_usdc: float = 20.5
    signal_spec: str = "tf5m:spring_hooke_45_-0.5_0.6"
    spacing_spec: str = "atr_60_4.5_0.35_1.40"
    tp_mode: str = "net_dyn"
    tp_net_pct: float = 1.5
    tp_fee_buffer_pct: float = 0.05
    time_in_force: str = "GTX"
    client_prefix: str = "Z1B218"
    poll_interval_sec: float = 0.5
    account_refresh_sec: float = 4.0

    def __post_init__(self) -> None:
        self.symbol = self.symbol.strip().upper()
        self.client_prefix = self.client_prefix.strip()
        self.time_in_force = self.time_in_force.strip().upper()
        self.tp_mode = self.tp_mode.strip().lower()
        if self.tp_mode not in {"net_dyn", "fixed"}:
            raise ValueError(f"unsupported tp_mode {self.tp_mode!r}; use 'net_dyn' or 'fixed'")
        if not self.symbol:
            raise ValueError("symbol must be non-empty")
        for field_name in (
            "zone_low",
            "zone_high",
            "max_open_qty",
            "base_order_qty",
            "min_notional_usdc",
            "tp_net_pct",
            "tp_fee_buffer_pct",
            "poll_interval_sec",
            "account_refresh_sec",
        ):
            val = float(getattr(self, field_name))
            if not math.isfinite(val):
                raise ValueError(f"{field_name} must be finite")
            setattr(self, field_name, val)
        if not (0.0 < self.zone_low < self.zone_high):
            raise ValueError(f"invalid zone [{self.zone_low}, {self.zone_high}]")
        if self.max_open_qty <= 0.0:
            raise ValueError("max_open_qty must be positive")
        if self.base_order_qty <= 0.0:
            raise ValueError("base_order_qty must be positive")
        if self.min_notional_usdc < 0.0:
            raise ValueError("min_notional_usdc must be non-negative")
        if self.tp_net_pct <= 0.0:
            raise ValueError("tp_net_pct must be positive")
        if self.tp_fee_buffer_pct < 0.0:
            raise ValueError("tp_fee_buffer_pct must be non-negative")
        if self.poll_interval_sec <= 0.0:
            raise ValueError("poll_interval_sec must be positive")
        if self.account_refresh_sec <= 0.0:
            raise ValueError("account_refresh_sec must be positive")
        if not self.client_prefix:
            raise ValueError("client_prefix must be non-empty")
        if self.time_in_force not in {"GTX", "GTC"}:
            raise ValueError(f"unsupported time_in_force {self.time_in_force!r}")

    def to_dict(self) -> dict[str, Any]:
        return {
            "symbol": self.symbol,
            "zone_high": self.zone_high,
            "zone_low": self.zone_low,
            "max_open_qty": self.max_open_qty,
            "base_order_qty": self.base_order_qty,
            "auto_min_notional": self.auto_min_notional,
            "min_notional_usdc": self.min_notional_usdc,
            "signal_spec": self.signal_spec,
            "spacing_spec": self.spacing_spec,
            "tp_mode": self.tp_mode,
            "tp_net_pct": self.tp_net_pct,
            "tp_fee_buffer_pct": self.tp_fee_buffer_pct,
            "time_in_force": self.time_in_force,
            "client_prefix": self.client_prefix,
            "poll_interval_sec": self.poll_interval_sec,
            "account_refresh_sec": self.account_refresh_sec,
        }


@dataclass
class Z1EngineTelemetry:
    running: bool = False
    warmed_up: bool = False
    position_mode: str = "UNKNOWN"
    last_tick_utc: str = ""
    last_bar_open_ms: int = 0
    last_price: float = 0.0
    mark_price: float = 0.0
    best_bid: float = 0.0
    best_ask: float = 0.0
    signal_value: int = 0
    signal_label: str = "WARMUP"
    spacing_pct: float = 0.35
    effective_tp_pct: float = 0.35
    next_order_qty: float = 0.012
    entry_gate_reason: str = "INIT"
    deferred_tp_count: int = 0
    fast_poll_ms: float = 0.0
    last_loop_ms: float = 0.0
    last_order_send_ms: float = 0.0
    avg_order_send_ms: float = 0.0
    last_order_cancel_ms: float = 0.0
    avg_order_cancel_ms: float = 0.0
    last_error: str = ""
    account: dict[str, Any] = field(default_factory=dict)
    owned_open_orders: list[dict[str, Any]] = field(default_factory=list)


class Z1GridEngine:
    """Stateful Plan Z1 execution engine, defaulting to the B-206 five-minute signal."""

    def __init__(
        self,
        *,
        config: Z1BotConfig,
        client: BinanceUmClient,
        ledger: Z1Ledger,
        clock_ms_fn: Callable[[], int] | None = None,
    ) -> None:
        self.config = config
        self.client = client
        self.ledger = ledger
        self._clock_ms = clock_ms_fn or (lambda: int(time.time() * 1000))
        self._lock = threading.RLock()

        self._signal: SignalProvider = create_signal_provider(config.signal_spec)
        self._spacing: SpacingProvider = create_spacing_provider(config.spacing_spec)
        self._tp_policy: DynamicTpPolicy = create_tp_policy("net_dyn")
        self.guardian = MarginGuardian(client=client, ledger=ledger)
        self._filters: SymbolFilters | None = None
        self._running = False
        self._warmed_up = False
        self._last_bar_open_ms = 0
        self._last_account_mono = 0.0
        self._last_klines_mono = 0.0
        self._send_samples = 0
        self._cancel_samples = 0
        self._deferred_missing_buys_log: set[int] = set()
        self._deferred_missing_tps_log: set[int] = set()
        self._last_reconcile_missing_mono: float = 0.0
        self._early_exit_last_reprice_mono: dict[int, float] = {}
        self._executor = ThreadPoolExecutor(max_workers=6, thread_name_prefix="z1-io")
        self._telemetry = Z1EngineTelemetry()

    def set_poll_interval(self, sec: float) -> float:
        with self._lock:
            raw = float(sec)
            if not math.isfinite(raw):
                raise ValueError("poll_interval_sec must be finite")
            val = max(0.15, min(10.0, raw))
            self.config.poll_interval_sec = val
            self.ledger.log_event("SPEED_SET", f"Fast loop interval set to {val:.2f}s")
            return val

    def _current_inventory_ratio(self) -> float:
        open_qty = sum(
            max(0.0, float(l["filled_buy_qty"] or 0.0) - float(l["filled_sell_qty"] or 0.0))
            for l in self.ledger.list_lots(("HOLDING", "OPEN_TP"))
        )
        return min(1.0, max(0.0, open_qty / max(float(self.config.max_open_qty), 1e-9)))

    def _compute_effective_tp_pct(self, spacing_pct: float, inventory_ratio: float) -> float:
        if self.config.tp_mode == "net_dyn":
            return float(self._tp_policy.target_net_pct(spacing_pct, inventory_ratio))
        return float(self.config.tp_net_pct)

    def set_max_open_qty(self, max_open_qty: float) -> float:
        with self._lock:
            val = float(max_open_qty)
            if not math.isfinite(val) or val <= 0.0:
                raise ValueError("max_open_qty must be positive and finite")
            prev = float(self.config.max_open_qty)
            self.config.max_open_qty = round(val, 6)
            inv_ratio = self._current_inventory_ratio()
            cur_sp = float(self._spacing.current_spacing_pct(inv_ratio))
            self._telemetry.spacing_pct = cur_sp
            self._telemetry.effective_tp_pct = round(self._compute_effective_tp_pct(cur_sp, inv_ratio), 4)
            self.ledger.log_event(
                "CAP_SET",
                f"Max Bot Cap updated: {prev:.4f} -> {self.config.max_open_qty:.4f} ETH",
            )
            return self.config.max_open_qty

    def set_sizing(
        self,
        *,
        auto_min_notional: bool,
        base_order_qty: float | None = None,
        min_notional_usdc: float | None = None,
        tp_mode: str | None = None,
        tp_net_pct: float | None = None,
        max_open_qty: float | None = None,
    ) -> dict[str, Any]:
        with self._lock:
            use_min_notional = bool(auto_min_notional)
            new_base = self.config.base_order_qty if base_order_qty is None else float(base_order_qty)
            new_notional = self.config.min_notional_usdc if min_notional_usdc is None else float(min_notional_usdc)
            new_tp_mode = self.config.tp_mode if tp_mode is None else str(tp_mode).strip().lower()
            new_tp_net = self.config.tp_net_pct if tp_net_pct is None else float(tp_net_pct)
            new_cap = self.config.max_open_qty if max_open_qty is None else float(max_open_qty)
            if not math.isfinite(new_base) or new_base <= 0.0:
                raise ValueError("base_order_qty must be positive and finite")
            if not math.isfinite(new_notional) or (use_min_notional and new_notional <= 0.0) or new_notional < 0.0:
                raise ValueError("min_notional_usdc must be positive and finite")
            if new_tp_mode not in {"net_dyn", "fixed"}:
                raise ValueError("tp_mode must be 'net_dyn' or 'fixed'")
            if not math.isfinite(new_tp_net) or new_tp_net <= 0.0:
                raise ValueError("tp_net_pct must be positive and finite")
            if not math.isfinite(new_cap) or new_cap <= 0.0:
                raise ValueError("max_open_qty must be positive and finite")
            self.config.auto_min_notional = use_min_notional
            self.config.base_order_qty = new_base
            self.config.min_notional_usdc = new_notional
            self.config.tp_mode = new_tp_mode
            self.config.tp_net_pct = new_tp_net
            self.config.max_open_qty = round(new_cap, 6)
            ref_px = self._telemetry.best_bid or self._telemetry.mark_price or self._telemetry.last_price
            if self._filters is not None and ref_px > 0:
                self._telemetry.next_order_qty = float(
                    compute_safe_order_qty(
                        price=Decimal(str(ref_px)),
                        filters=self._filters,
                        base_qty=Decimal(str(new_base)),
                        min_notional_usdc=Decimal(str(new_notional)),
                        auto_min_notional=use_min_notional,
                    )
                )
            else:
                self._telemetry.next_order_qty = new_base
            inv_ratio = self._current_inventory_ratio()
            cur_sp = float(self._spacing.current_spacing_pct(inv_ratio))
            self._telemetry.spacing_pct = cur_sp
            self._telemetry.effective_tp_pct = round(self._compute_effective_tp_pct(cur_sp, inv_ratio), 4)
            mode_desc = (
                f"Min Notional ({new_notional:.2f} USDC)"
                if use_min_notional
                else f"Base Lot ({new_base:.4f} ETH)"
            )
            tp_desc = f"Dynamic net_dyn ({self._telemetry.effective_tp_pct:.2f}%)" if new_tp_mode == "net_dyn" else f"Fixed ({new_tp_net:.2f}%)"
            self.ledger.log_event(
                "SIZING_SET",
                f"Settings: {mode_desc} -> next_qty={self._telemetry.next_order_qty:.4f} ETH | Cap={self.config.max_open_qty:.3f} ETH | TP={tp_desc}",
            )
            return {
                "auto_min_notional": self.config.auto_min_notional,
                "base_order_qty": self.config.base_order_qty,
                "min_notional_usdc": self.config.min_notional_usdc,
                "max_open_qty": self.config.max_open_qty,
                "tp_mode": self.config.tp_mode,
                "tp_net_pct": self.config.tp_net_pct,
                "effective_tp_pct": self._telemetry.effective_tp_pct,
                "next_order_qty": self._telemetry.next_order_qty,
            }

    def set_last_error(self, message: str) -> None:
        with self._lock:
            self._telemetry.last_error = str(message)

    @staticmethod
    def _is_deterministic_order_reject(exc: BinanceApiError) -> bool:
        """Return True only when Binance explicitly rejected order placement before acceptance."""
        return 400 <= exc.status < 500 and exc.code != -1007

    def _place_order_timed(self, **kwargs: Any) -> dict[str, Any]:
        t0 = time.perf_counter()
        resp = self.client.place_limit_order(**kwargs)
        ms = (time.perf_counter() - t0) * 1000.0
        self._send_samples += 1
        n = self._send_samples
        self._telemetry.last_order_send_ms = round(ms, 2)
        self._telemetry.avg_order_send_ms = round(
            ((self._telemetry.avg_order_send_ms * (n - 1)) + ms) / n, 2
        )
        return resp

    def _cancel_order_timed(self, client_order_id: str) -> dict[str, Any]:
        t0 = time.perf_counter()
        resp = self.client.cancel_owned_order(client_order_id)
        ms = (time.perf_counter() - t0) * 1000.0
        self._cancel_samples += 1
        n = self._cancel_samples
        self._telemetry.last_order_cancel_ms = round(ms, 2)
        self._telemetry.avg_order_cancel_ms = round(
            ((self._telemetry.avg_order_cancel_ms * (n - 1)) + ms) / n, 2
        )
        return resp

    @property
    def is_running(self) -> bool:
        with self._lock:
            return self._running

    def start(self) -> None:
        with self._lock:
            if not self._warmed_up:
                self.warmup()
            self._running = True
            self._telemetry.running = True
            self._telemetry.last_error = ""
            self.ledger.log_event("ENGINE_START", f"Started Z1 {self.config.symbol} zone [{self.config.zone_low:.0f}, {self.config.zone_high:.0f}]")

    def stop(self) -> None:
        with self._lock:
            self._running = False
            self._telemetry.running = False
            self._telemetry.entry_gate_reason = "PAUSED"
            self.ledger.log_event("ENGINE_STOP", "Paused automated order placement")

    def close(self) -> None:
        self.stop()
        self._executor.shutdown(wait=False)

    def warmup(self) -> None:
        with self._lock:
            self.client.sync_server_time()
            self._filters = self.client.fetch_symbol_filters()
            mode = self.client.resolve_position_mode()
            self._telemetry.position_mode = mode
            self._signal.reset()
            self._spacing.reset()
            self._last_bar_open_ms = 0
            bars = self.client.fetch_klines(interval="1m", limit=1000)
            self._ingest_closed_bars(bars)
            self._warmed_up = True
            self._telemetry.warmed_up = True
            self._last_klines_mono = time.monotonic()
            self._telemetry.account = self.client.fetch_account_summary()
            self._last_account_mono = time.monotonic()
            self.reconcile_owned_orders()
            self.recover_missed_buy_fills()
            self.ledger.log_event(
                "WARMUP_OK",
                f"Warmed signal {self.config.signal_spec} on {self.config.symbol} ({mode}, bars_last={self._last_bar_open_ms}, signal={self._telemetry.signal_label})",
            )

    def _ingest_closed_bars(self, bars: list[Bar]) -> None:
        now_ms = self._clock_ms()
        closed = [b for b in bars if b.close_time_ms <= now_ms]
        if not closed and len(bars) > 1:
            # Mock klines may omit realistic wall-clock timestamps; drop trailing live bar when in doubt.
            closed = bars[:-1]
        for bar in closed:
            if bar.open_time_ms <= self._last_bar_open_ms:
                continue
            sig = int(self._signal.on_closed_bar(bar))
            self._spacing.on_closed_bar(bar)
            self._last_bar_open_ms = bar.open_time_ms
            self._telemetry.last_bar_open_ms = bar.open_time_ms
            self._telemetry.last_price = float(bar.close)
            self._telemetry.signal_value = sig
            self._telemetry.signal_label = {1: "ARMED (+1)", -1: "PAUSED (-1)"}.get(sig, "WARMUP (0)")

    @staticmethod
    def _aggregate_trades(trades: list[dict[str, Any]]) -> dict[str, dict[str, float]]:
        by_order: dict[str, dict[str, float]] = {}
        for row in trades:
            oid = str(row.get("orderId") or "")
            if not oid:
                continue
            bucket = by_order.setdefault(oid, {"qty": 0.0, "quote": 0.0, "fee": 0.0, "pnl": 0.0})
            qty = float(row.get("qty") or 0.0)
            price = float(row.get("price") or 0.0)
            bucket["qty"] += qty
            bucket["quote"] += qty * price
            bucket["fee"] += float(row.get("commission") or 0.0)
            bucket["pnl"] += float(row.get("realizedPnl") or 0.0)
        return by_order

    def _record_trades_for_order(
        self,
        order_id: str,
        trades: list[dict[str, Any]],
        *,
        client_order_id: str = "",
        lot_id: int = 0,
    ) -> None:
        if not order_id:
            return
        for row in trades:
            if str(row.get("orderId") or "") != str(order_id):
                continue
            tid = str(row.get("id") or "")
            if not tid:
                continue
            self.ledger.record_trade_once(
                trade_id=tid,
                order_id=str(order_id),
                side=str(row.get("side") or ""),
                qty=float(row.get("qty") or 0.0),
                price=float(row.get("price") or 0.0),
                commission=float(row.get("commission") or 0.0),
                realized_pnl=float(row.get("realizedPnl") or 0.0),
                client_order_id=client_order_id,
                lot_id=lot_id,
                is_maker=bool(row.get("maker", True)),
                trade_time_ms=int(row.get("time") or 0),
            )

    def _query_order_safe(self, client_order_id: str, *, order_id: str = "") -> dict[str, Any] | None:
        try:
            return self.client.fetch_order_by_client_id(client_order_id, order_id=order_id)
        except BinanceApiError as exc:
            if exc.code in (-2013, -2011):
                return None
            raise

    @staticmethod
    def _utc_age_sec(ts_utc: str) -> float:
        raw = str(ts_utc or "").strip()
        if not raw:
            return math.inf
        try:
            if raw.endswith("Z"):
                raw = raw[:-1] + "+00:00"
            dt = datetime.fromisoformat(raw)
            if dt.tzinfo is None:
                dt = dt.replace(tzinfo=timezone.utc)
            return max(0.0, (datetime.now(timezone.utc) - dt).total_seconds())
        except ValueError:
            return math.inf

    def recover_missed_buy_fills(self) -> int:
        """Startup audit recovering CANCELED BUY lots that have a real orderId and filled on Binance."""
        with self._lock:
            canceled = [
                l
                for l in reversed(self.ledger.list_lots(("CANCELED",)))
                if str(l["buy_order_id"] or "").strip() and float(l["filled_buy_qty"] or 0.0) <= 1e-9
            ]
            if not canceled:
                return 0
            try:
                verified_list = json.loads(self.ledger.get_meta("verified_canceled_oids", "[]") or "[]")
                verified = {str(x) for x in verified_list if str(x)}
            except Exception:
                verified = set()

            candidates = [l for l in canceled if str(l["buy_order_id"]) not in verified]
            if not candidates:
                return 0

            trades = self.client.fetch_user_trades(limit=500)
            trade_stats = self._aggregate_trades(trades)
            exchange_pos = float(self._telemetry.account.get("exchange_pos_qty") or 0.0)
            bot_open = float(self.ledger.summary().get("bot_open_qty") or 0.0)
            recovered = 0

            for lot in candidates:
                lot_id = int(lot["lot_id"])
                cid = str(lot["client_buy_id"])
                buy_oid = str(lot["buy_order_id"])
                t_info = trade_stats.get(buy_oid, {})
                filled_qty = float(t_info.get("qty") or 0.0)
                avg_price = (t_info["quote"] / filled_qty) if filled_qty > 1e-9 and t_info.get("quote", 0.0) > 0.0 else 0.0
                fee = float(t_info.get("fee") or 0.0)
                order = None
                if filled_qty <= 1e-9:
                    order = self._query_order_safe(cid, order_id=buy_oid)
                    if order is not None:
                        filled_qty = float(order.get("executedQty") or 0.0)
                        avg_price = float(order.get("avgPrice") or 0.0)
                        if avg_price <= 0.0 and filled_qty > 1e-9:
                            cum_q = float(order.get("cumQuote") or 0.0)
                            avg_price = (cum_q / filled_qty) if cum_q > 0.0 else float(lot["target_buy_price"])

                if filled_qty > 1e-9:
                    if avg_price <= 0.0:
                        avg_price = float(lot["target_buy_price"])
                    if (bot_open + filled_qty) > (exchange_pos + 1e-6):
                        self.ledger.log_event(
                            "BUY_RECOVERY_SKIPPED",
                            f"Skipped restoring {cid} ({filled_qty:.4f} ETH): exchange_pos {exchange_pos:.4f} < {bot_open + filled_qty:.4f}",
                            level="WARN",
                        )
                        verified.add(buy_oid)
                        continue
                    self._record_trades_for_order(buy_oid, trades, client_order_id=cid, lot_id=lot_id)
                    self.ledger.mark_buy_filled(
                        lot_id,
                        filled_qty=filled_qty,
                        avg_price=avg_price,
                        buy_fee_usd=fee,
                        status="HOLDING",
                    )
                    bot_open += filled_qty
                    recovered += 1
                    self.ledger.log_event(
                        "BUY_FILL_RECOVERED",
                        f"Recovered missed BUY fill for lot #{lot_id} ({cid}, orderId={buy_oid}): {filled_qty:.4f} ETH @ {avg_price:.2f}",
                        level="WARN",
                    )
                elif order is not None and str(order.get("status") or "").upper() in {"CANCELED", "EXPIRED", "REJECTED"}:
                    verified.add(buy_oid)

            self.ledger.set_meta("verified_canceled_oids", json.dumps(sorted(verified)[-200:]))
            return recovered

    def reconcile_owned_orders(self, owned_open: list[dict[str, Any]] | None = None) -> tuple[list[dict[str, Any]], bool]:
        """Reconcile bot-owned open orders & fills exclusively by Z1B218 clientOrderId prefix.

        Also adopts exchange-side orphan bot orders (e.g. after timeout/crash mid-order)
        and skips `userTrades` queries on steady-state fast ticks when all orders match.
        """
        with self._lock:
            if owned_open is None:
                owned_open = self.client.fetch_owned_open_orders()
            open_by_cid = {str(o.get("clientOrderId") or ""): o for o in owned_open}
            open_buys = self.ledger.list_lots(("OPEN_BUY",))
            open_tps = self.ledger.list_lots(("OPEN_TP",))
            changed = False

            # Adopt exchange-side orphan bot orders absent from local SQLite so we never duplicate orders.
            known_open_buy_cids = {str(l["client_buy_id"]) for l in open_buys}
            known_open_tp_cids = {str(l["client_sell_id"]) for l in open_tps if str(l["client_sell_id"])}
            adopted_any = False
            for cid, order_row in open_by_cid.items():
                if not cid.startswith(self.config.client_prefix):
                    continue
                side = str(order_row.get("side") or "").upper()
                oid = str(order_row.get("orderId") or "")
                px = float(order_row.get("price") or 0.0)
                qty = float(order_row.get("origQty") or 0.0)
                if side == "BUY" and cid not in known_open_buy_cids:
                    if self.ledger.find_lot_by_client_buy_id(cid) is None:
                        adopted_id = self.ledger.adopt_orphan_buy_lot(
                            client_buy_id=cid,
                            buy_order_id=oid,
                            price=px,
                            qty=qty,
                        )
                        if adopted_id is not None:
                            self.ledger.log_event(
                                "ORPHAN_BUY_ADOPTED",
                                f"Adopted exchange BUY {cid} as lot #{adopted_id} ({qty:.4f} ETH @ {px:.2f})",
                                level="WARN",
                            )
                            adopted_any = True
                            changed = True
                elif side == "SELL" and cid not in known_open_tp_cids:
                    match = re.search(r"_TP(\d+)$", cid)
                    if match:
                        target_lot = self.ledger.get_lot(int(match.group(1)))
                        if target_lot is not None and target_lot["status"] == "HOLDING":
                            self.ledger.attach_tp_order(
                                int(target_lot["lot_id"]),
                                client_sell_id=cid,
                                sell_order_id=oid,
                                tp_price=px,
                            )
                            self.ledger.log_event(
                                "ORPHAN_TP_ADOPTED",
                                f"Re-attached exchange TP {cid} to lot #{target_lot['lot_id']} @ {px:.2f}",
                                level="WARN",
                            )
                            adopted_any = True
                            changed = True
            if adopted_any:
                open_buys = self.ledger.list_lots(("OPEN_BUY",))
                open_tps = self.ledger.list_lots(("OPEN_TP",))

            # Backfill exchange orderId on open intents persisted before a crash/timeout.
            for lot in open_buys:
                cid = str(lot["client_buy_id"])
                if not str(lot["buy_order_id"] or "") and cid in open_by_cid:
                    oid = str(open_by_cid[cid].get("orderId") or "")
                    if oid:
                        self.ledger.update_buy_order_id(int(lot["lot_id"]), oid)
            for lot in open_tps:
                cid = str(lot["client_sell_id"] or "")
                if cid and not str(lot["sell_order_id"] or "") and cid in open_by_cid:
                    oid = str(open_by_cid[cid].get("orderId") or "")
                    if oid:
                        self.ledger.attach_tp_order(
                            int(lot["lot_id"]),
                            client_sell_id=cid,
                            sell_order_id=oid,
                            tp_price=float(lot["tp_price"] or open_by_cid[cid].get("price") or 0.0),
                        )

            missing_buys = [l for l in open_buys if str(l["client_buy_id"]) not in open_by_cid]
            missing_tps = [l for l in open_tps if str(l["client_sell_id"]) not in open_by_cid]
            if not missing_buys and not missing_tps:
                self._telemetry.owned_open_orders = owned_open
                return owned_open, changed

            # Avoid hammering userTrades/order endpoints on 0.5s ticks when waiting on previously deferred orders.
            all_deferred_before = all(int(l["lot_id"]) in self._deferred_missing_buys_log for l in missing_buys) and all(
                int(l["lot_id"]) in self._deferred_missing_tps_log for l in missing_tps
            )
            now_mono = time.monotonic()
            if all_deferred_before and (now_mono - self._last_reconcile_missing_mono) < 5.0:
                self._telemetry.owned_open_orders = owned_open
                return owned_open, changed
            self._last_reconcile_missing_mono = now_mono

            f_trades = self._executor.submit(self.client.fetch_user_trades, 200)
            buy_queries = {
                int(l["lot_id"]): self._executor.submit(
                    self._query_order_safe, str(l["client_buy_id"]), order_id=str(l["buy_order_id"] or "")
                )
                for l in missing_buys
            }
            tp_queries = {
                int(l["lot_id"]): self._executor.submit(
                    self._query_order_safe, str(l["client_sell_id"]), order_id=str(l["sell_order_id"] or "")
                )
                for l in missing_tps
                if str(l["client_sell_id"])
            }
            trades = f_trades.result()
            trade_stats = self._aggregate_trades(trades)

            for lot in missing_buys:
                lot_id = int(lot["lot_id"])
                cid = str(lot["client_buy_id"])
                buy_oid = str(lot["buy_order_id"] or "")
                order = buy_queries[lot_id].result()
                if order is None:
                    self._record_trades_for_order(buy_oid, trades, client_order_id=cid, lot_id=lot_id)
                    t_info = trade_stats.get(buy_oid, {}) if buy_oid else {}
                    t_qty = float(t_info.get("qty") or 0.0)
                    if t_qty > 1e-9:
                        avg_price = (
                            t_info["quote"] / t_qty if t_info.get("quote", 0.0) > 0.0 else float(lot["target_buy_price"])
                        )
                        fee = float(t_info.get("fee") or 0.0)
                        self.ledger.mark_buy_filled(
                            lot_id,
                            filled_qty=t_qty,
                            avg_price=avg_price,
                            buy_fee_usd=fee,
                            status="HOLDING",
                        )
                        self.ledger.log_event(
                            "BUY_FILLED",
                            f"Lot #{lot_id} filled via trades {t_qty:.4f} ETH @ {avg_price:.2f} (fee={fee:.4f})",
                        )
                        self._deferred_missing_buys_log.discard(lot_id)
                        changed = True
                        continue
                    grace_sec = 120.0 if buy_oid else 5.0
                    age_sec = self._utc_age_sec(str(lot["created_utc"] or ""))
                    if age_sec < grace_sec:
                        if lot_id not in self._deferred_missing_buys_log:
                            self._deferred_missing_buys_log.add(lot_id)
                            self.ledger.log_event(
                                "BUY_RECONCILE_WAIT",
                                f"Buy {cid} (orderId={buy_oid or '-'}) pending exchange index ({age_sec:.1f}s/{grace_sec:.0f}s); keeping OPEN_BUY",
                                level="WARN",
                            )
                        continue
                    self._deferred_missing_buys_log.discard(lot_id)
                    self.ledger.mark_buy_canceled(lot_id)
                    self.ledger.log_event("BUY_MISSING", f"Buy {cid} not found on exchange; marked closed", level="WARN")
                    changed = True
                    continue
                status = str(order.get("status") or "").upper()
                oid = str(order.get("orderId") or buy_oid)
                self._record_trades_for_order(oid, trades, client_order_id=cid, lot_id=lot_id)
                filled_qty = float(order.get("executedQty") or 0.0)
                t_info = trade_stats.get(oid, {})
                if filled_qty <= 1e-9 and t_info.get("qty", 0.0) > 1e-9:
                    filled_qty = float(t_info["qty"])
                avg_price = float(order.get("avgPrice") or 0.0)
                if avg_price <= 0.0:
                    cum_quote = float(order.get("cumQuote") or 0.0)
                    if cum_quote > 0.0 and filled_qty > 1e-9:
                        avg_price = cum_quote / filled_qty
                    elif t_info.get("qty", 0.0) > 1e-9:
                        avg_price = t_info["quote"] / t_info["qty"]
                    else:
                        avg_price = float(lot["target_buy_price"])
                fee = float(t_info.get("fee", 0.0))
                if filled_qty > 1e-9 and status in {"FILLED", "CANCELED", "EXPIRED", "PARTIALLY_FILLED"}:
                    if status == "FILLED" or status in {"CANCELED", "EXPIRED"}:
                        self._deferred_missing_buys_log.discard(lot_id)
                        self.ledger.mark_buy_filled(
                            lot_id,
                            filled_qty=filled_qty,
                            avg_price=avg_price,
                            buy_fee_usd=fee,
                            status="HOLDING",
                        )
                        self.ledger.log_event(
                            "BUY_FILLED",
                            f"Lot #{lot_id} filled {filled_qty:.4f} ETH @ {avg_price:.2f} (fee={fee:.4f})",
                        )
                        changed = True
                elif status in {"CANCELED", "EXPIRED", "REJECTED"}:
                    self._deferred_missing_buys_log.discard(lot_id)
                    self.ledger.mark_buy_canceled(lot_id)
                    self.ledger.log_event("BUY_CANCELED", f"Buy {cid} ended with status {status}")
                    changed = True

            for lot in missing_tps:
                lot_id = int(lot["lot_id"])
                cid = str(lot["client_sell_id"])
                sell_oid = str(lot["sell_order_id"] or "")
                if not cid:
                    continue
                held_qty = float(lot["filled_buy_qty"] or 0.0)
                prev_sold = float(lot["filled_sell_qty"] or 0.0)
                order = tp_queries[lot_id].result()
                if order is None:
                    self._record_trades_for_order(sell_oid, trades, client_order_id=cid, lot_id=lot_id)
                    t_info = trade_stats.get(sell_oid, {}) if sell_oid else {}
                    t_sell = float(t_info.get("qty") or 0.0)
                    if t_sell > 1e-9:
                        avg_exit = t_info["quote"] / t_sell if t_info.get("quote", 0.0) > 0.0 else float(lot["tp_price"] or 0.0)
                        sell_fee = float(t_info.get("fee") or 0.0)
                        if (prev_sold + t_sell) >= held_qty - 1e-9:
                            self.ledger.mark_tp_filled(
                                lot_id,
                                filled_sell_qty=t_sell,
                                avg_exit_price=avg_exit,
                                sell_fee_usd=sell_fee,
                            )
                            self.ledger.log_event("TP_FILLED", f"Lot #{lot_id} TP closed via trades {t_sell:.4f} ETH @ {avg_exit:.2f}")
                        else:
                            self.ledger.record_tp_partial_and_clear(
                                lot_id,
                                filled_sell_qty=t_sell,
                                avg_exit_price=avg_exit,
                                sell_fee_usd=sell_fee,
                            )
                            self.ledger.log_event(
                                "TP_PARTIAL_CLEARED",
                                f"TP {cid} partially filled via trades {t_sell:.4f} ETH @ {avg_exit:.2f}",
                                level="WARN",
                            )
                        self._deferred_missing_tps_log.discard(lot_id)
                        changed = True
                        continue
                    if sell_oid and self._utc_age_sec(str(lot["updated_utc"] or "")) < 60.0:
                        if lot_id not in self._deferred_missing_tps_log:
                            self._deferred_missing_tps_log.add(lot_id)
                            self.ledger.log_event(
                                "TP_RECONCILE_WAIT",
                                f"TP {cid} (orderId={sell_oid}) pending exchange index; deferring clear",
                                level="WARN",
                            )
                        continue
                    self._deferred_missing_tps_log.discard(lot_id)
                    self.ledger.clear_tp_order(lot_id)
                    self.ledger.log_event("TP_MISSING", f"TP {cid} absent; returned lot #{lot_id} to HOLDING", level="WARN")
                    changed = True
                    continue
                status = str(order.get("status") or "").upper()
                oid = str(order.get("orderId") or sell_oid)
                self._record_trades_for_order(oid, trades, client_order_id=cid, lot_id=lot_id)
                t_info = trade_stats.get(oid, {})
                filled_sell = float(order.get("executedQty") or 0.0)
                if filled_sell <= 1e-9 and t_info.get("qty", 0.0) > 1e-9:
                    filled_sell = float(t_info["qty"])
                avg_exit = float(order.get("avgPrice") or 0.0)
                if avg_exit <= 0.0:
                    cum_quote = float(order.get("cumQuote") or 0.0)
                    if cum_quote > 0.0 and filled_sell > 1e-9:
                        avg_exit = cum_quote / filled_sell
                    elif t_info.get("qty", 0.0) > 1e-9:
                        avg_exit = t_info["quote"] / t_info["qty"]
                    else:
                        avg_exit = float(lot["tp_price"] or 0.0)
                sell_fee = float(t_info.get("fee", 0.0))
                held_qty = float(lot["filled_buy_qty"] or 0.0)
                prev_sold = float(lot["filled_sell_qty"] or 0.0)
                if status == "FILLED" or (filled_sell > 1e-9 and (prev_sold + filled_sell) >= held_qty - 1e-9):
                    self.ledger.mark_tp_filled(
                        lot_id,
                        filled_sell_qty=filled_sell,
                        avg_exit_price=avg_exit,
                        sell_fee_usd=sell_fee,
                    )
                    self.ledger.log_event(
                        "TP_FILLED",
                        f"Lot #{lot_id} TP closed {filled_sell:.4f} ETH @ {avg_exit:.2f}",
                    )
                    changed = True
                elif status in {"CANCELED", "EXPIRED", "REJECTED"}:
                    if filled_sell > 1e-9:
                        self.ledger.record_tp_partial_and_clear(
                            lot_id,
                            filled_sell_qty=filled_sell,
                            avg_exit_price=avg_exit,
                            sell_fee_usd=sell_fee,
                        )
                        rem_after = max(0.0, held_qty - (prev_sold + filled_sell))
                        self.ledger.log_event(
                            "TP_PARTIAL_CLEARED",
                            f"TP {cid} partially filled {filled_sell:.4f} ETH @ {avg_exit:.2f} ({status}); remaining {rem_after:.4f} ETH returned to HOLDING",
                            level="WARN",
                        )
                    else:
                        self.ledger.clear_tp_order(lot_id)
                        self.ledger.log_event("TP_CLEARED", f"TP {cid} ended ({status}); will re-arm lot #{lot_id}")
                    changed = True

            self._telemetry.owned_open_orders = owned_open
            return owned_open, changed

    def _percent_price_bounds(self, mark_price: float, filters: SymbolFilters) -> tuple[Decimal, Decimal]:
        m = Decimal(str(mark_price))
        low = filters.round_price_up(m * filters.pct_down * Decimal("1.005"))
        high = filters.round_price_down(m * filters.pct_up * Decimal("0.995"))
        return low, high

    def request_early_exit(
        self,
        lot_ids: list[int] | None = None,
        *,
        min_profit_pct: float = 0.05,
    ) -> dict[str, Any]:
        """Queue open lots to exit via Maker LIMIT GTX SELL near top Ask whenever above cost."""
        with self._lock:
            pct = float(min_profit_pct)
            if not math.isfinite(pct) or pct < 0.02:
                raise ValueError("min_profit_pct must be >= 0.02")
            open_lots = self.ledger.list_lots(("HOLDING", "OPEN_TP"))
            open_by_id = {int(l["lot_id"]): l for l in open_lots}
            if lot_ids:
                targets = [int(x) for x in lot_ids if int(x) in open_by_id]
            else:
                rec_events = [e for e in self.ledger.recent_events(limit=250) if e.get("code") == "BUY_FILL_RECOVERED"]
                parsed_ids: list[int] = []
                for ev in rec_events:
                    m = re.search(r"lot #(\d+)", str(ev.get("message") or ""))
                    if m and int(m.group(1)) in open_by_id:
                        parsed_ids.append(int(m.group(1)))
                targets = sorted(set(parsed_ids))
            if not targets:
                return {"queued_lot_ids": [], "early_exit_lots": sorted(self.ledger.get_early_exit_lots().keys())}
            updated = self.ledger.set_early_exit_lots(targets, min_profit_pct=pct)
            self.ledger.log_event(
                "EARLY_EXIT_QUEUED",
                f"Queued Maker LIMIT exit (+{pct:.2f}% min) for lots {targets}",
            )
            return {"queued_lot_ids": targets, "early_exit_lots": sorted(updated.keys())}

    def _sync_holding_tps(
        self,
        *,
        filters: SymbolFilters,
        bid: float,
        ask: float = 0.0,
        mark_price: float,
        lower_bound: Decimal,
        upper_bound: Decimal,
    ) -> None:
        deferred = 0
        min_maker_sell = filters.round_price_down(Decimal(str(bid))) + filters.tick_size
        ask_d = filters.round_price_up(Decimal(str(ask))) if ask > 0.0 else min_maker_sell
        fast_maker_sell = max(min_maker_sell, ask_d)
        markup = Decimal("1") + (Decimal(str(self.config.tp_net_pct)) + Decimal(str(self.config.tp_fee_buffer_pct))) / Decimal("100")
        inv_ratio = self._current_inventory_ratio()
        cur_spacing_pct = float(self._spacing.current_spacing_pct(inv_ratio))
        eff_tp_pct = self._compute_effective_tp_pct(cur_spacing_pct, inv_ratio)
        self._telemetry.spacing_pct = cur_spacing_pct
        self._telemetry.effective_tp_pct = round(eff_tp_pct, 4)

        early_exit = self.ledger.get_early_exit_lots()
        if early_exit:
            now_mono = time.monotonic()
            needs_reconcile = False
            for lot in self.ledger.list_lots(("OPEN_TP",)):
                lot_id = int(lot["lot_id"])
                if lot_id not in early_exit:
                    continue
                avg_entry = Decimal(str(lot["avg_entry_price"] or 0.0))
                if avg_entry <= 0:
                    continue
                floor_px = filters.round_price_up(avg_entry * (Decimal("1") + Decimal(str(early_exit[lot_id])) / Decimal("100")))
                desired_px = max(floor_px, fast_maker_sell)
                if desired_px > upper_bound or desired_px < lower_bound:
                    continue
                cur_tp = Decimal(str(lot["tp_price"] or 0.0))
                sell_cid = str(lot["client_sell_id"] or "")
                if not sell_cid:
                    continue
                if cur_tp > desired_px + filters.tick_size * Decimal("2"):
                    if (now_mono - self._early_exit_last_reprice_mono.get(lot_id, 0.0)) < 1.5:
                        continue
                    try:
                        cancel_resp = self._cancel_order_timed(sell_cid)
                    except BinanceApiError as exc:
                        if exc.code in (-2011, -2013):
                            needs_reconcile = True
                            continue
                        raise
                    exec_qty = float(cancel_resp.get("executedQty") or 0.0) if isinstance(cancel_resp, dict) else 0.0
                    cancel_status = str(cancel_resp.get("status") or "").upper() if isinstance(cancel_resp, dict) else ""
                    if exec_qty > 1e-9 or (cancel_status and cancel_status != "CANCELED"):
                        needs_reconcile = True
                        continue
                    self._early_exit_last_reprice_mono[lot_id] = now_mono
                    self.ledger.clear_tp_order(lot_id)
                    self.ledger.log_event(
                        "TP_EARLY_REPRICE",
                        f"Canceled high TP {sell_cid} @ {float(cur_tp):.2f} -> fast LIMIT GTX @ {float(desired_px):.2f}",
                    )
            if needs_reconcile:
                self.reconcile_owned_orders()

        for lot in self.ledger.list_lots(("HOLDING",)):
            lot_id = int(lot["lot_id"])
            avg_entry = Decimal(str(lot["avg_entry_price"] or 0.0))
            prior_sold = Decimal(str(lot["filled_sell_qty"] or 0.0))
            rem_raw = Decimal(str(lot["filled_buy_qty"] or 0.0)) - prior_sold
            qty = filters.round_qty_down(max(Decimal("0"), rem_raw))
            if avg_entry <= 0:
                continue
            if qty < filters.min_qty:
                if prior_sold > Decimal("1e-9"):
                    self.ledger.mark_tp_filled(lot_id, filled_sell_qty=0.0, avg_exit_price=0.0, sell_fee_usd=0.0)
                    self.ledger.log_event(
                        "TP_DUST_CLOSED",
                        f"Lot #{lot_id} remaining {rem_raw} ETH below min_qty after partial TP; marked CLOSED",
                    )
                continue
            if lot_id in early_exit:
                floor_px = filters.round_price_up(avg_entry * (Decimal("1") + Decimal(str(early_exit[lot_id])) / Decimal("100")))
                tp_price = max(floor_px, fast_maker_sell)
            elif self.config.tp_mode == "net_dyn":
                net_pct_d = Decimal(f"{eff_tp_pct:.5f}")
                cost_basis = avg_entry * qty
                filled_buy = Decimal(str(lot["filled_buy_qty"] or 0.0))
                raw_buy_fee = max(Decimal("0"), Decimal(str(lot.get("buy_fee_usd") or 0.0)))
                buy_fee = (raw_buy_fee * (qty / filled_buy)) if filled_buy > Decimal("1e-12") else Decimal("0")
                exit_buf = max(self._tp_policy.exit_fee_buffer_pct, Decimal(str(self.config.tp_fee_buffer_pct)))
                profit = cost_basis * net_pct_d / Decimal("100")
                denom = qty * (Decimal("1") - exit_buf / Decimal("100"))
                target_tp = filters.round_price_up((cost_basis + profit + buy_fee) / denom)
                tp_price = max(target_tp, min_maker_sell)
            else:
                target_tp = filters.round_price_up(avg_entry * markup)
                tp_price = max(target_tp, min_maker_sell)
            if tp_price > upper_bound or tp_price < lower_bound:
                deferred += 1
                continue
            cid = self.ledger.next_client_id(f"TP{lot_id}", model_spec=str(lot.get("model_spec") or ""), price=tp_price)
            # Persist TP intent before exchange POST so timeout/crash cannot trigger duplicate sells.
            self.ledger.attach_tp_order(
                lot_id,
                client_sell_id=cid,
                sell_order_id="",
                tp_price=float(tp_price),
            )
            try:
                resp = self._place_order_timed(
                    side="SELL",
                    qty=qty,
                    price=tp_price,
                    client_order_id=cid,
                    time_in_force=self.config.time_in_force,
                    reduce_only=True,
                )
            except BinanceApiError as exc:
                if self._is_deterministic_order_reject(exc):
                    self.ledger.clear_tp_order(lot_id)
                if exc.code == -5022:
                    self.ledger.log_event("GTX_RETRY_TP", f"Lot #{lot_id} TP {tp_price} rejected GTX post-only; retry next tick", level="WARN")
                    continue
                raise
            self.ledger.attach_tp_order(
                lot_id,
                client_sell_id=cid,
                sell_order_id=str(resp.get("orderId") or ""),
                tp_price=float(tp_price),
            )
            self.ledger.log_event(
                "TP_PLACED",
                f"Placed LIMIT {self.config.time_in_force} TP SELL {qty} ETH @ {tp_price} for lot #{lot_id} ({cid})",
            )
        self._telemetry.deferred_tp_count = deferred

    def _resolve_target_buy_price(
        self,
        *,
        filters: SymbolFilters,
        bid: float,
        ask: float,
        spacing_pct: float,
        held_lots: list[dict[str, Any]],
    ) -> Decimal:
        """Compute highest Maker BUY price <= top-of-book that clears spacing of all held lots.

        If top-of-book sits inside a held lot's spacing band, pre-stages the Bid at the next valid
        lower grid level so Maker queue priority waits on the exchange order book before dips.
        """
        raw_maker_bid = min(Decimal(str(bid)), Decimal(str(ask)) - filters.tick_size)
        candidate = filters.round_price_down(raw_maker_bid)
        if candidate <= 0:
            return candidate
        held_entries = sorted(
            (float(lot["avg_entry_price"] or 0.0) for lot in held_lots if float(lot["avg_entry_price"] or 0.0) > 0.0),
            reverse=True,
        )
        spacing_ratio = Decimal("1") + Decimal(str(spacing_pct)) / Decimal("100")
        for entry_p in held_entries:
            if within_spacing(float(candidate), entry_p, spacing_pct, float(filters.tick_size)):
                step_down = filters.round_price_down(Decimal(str(entry_p)) / spacing_ratio)
                while step_down > 0 and within_spacing(float(step_down), entry_p, spacing_pct, float(filters.tick_size)):
                    step_down -= filters.tick_size
                if step_down < candidate:
                    candidate = step_down
        return candidate

    def _sync_buy_grid(
        self,
        *,
        filters: SymbolFilters,
        bid: float,
        ask: float,
        mark_price: float,
        lower_bound: Decimal,
        upper_bound: Decimal,
    ) -> None:
        summary = self.ledger.summary(current_price=mark_price)
        open_qty = Decimal(str(summary["bot_open_qty"]))
        committed_qty = Decimal(str(summary["bot_committed_qty"]))
        cap_qty = Decimal(str(self.config.max_open_qty))
        inv_ratio = min(1.0, float(open_qty / cap_qty)) if cap_qty > 0 else 1.0
        spacing_pct = float(self._spacing.current_spacing_pct(inventory_ratio=inv_ratio))
        self._telemetry.spacing_pct = spacing_pct

        held_lots = self.ledger.list_lots(("HOLDING", "OPEN_TP"))
        target_buy = self._resolve_target_buy_price(
            filters=filters,
            bid=bid,
            ask=ask,
            spacing_pct=spacing_pct,
            held_lots=held_lots,
        )
        if target_buy > 0:
            order_qty = compute_safe_order_qty(
                price=target_buy,
                filters=filters,
                base_qty=Decimal(str(self.config.base_order_qty)),
                min_notional_usdc=Decimal(str(self.config.min_notional_usdc)),
                auto_min_notional=self.config.auto_min_notional,
            )
        else:
            order_qty = Decimal(str(self.config.base_order_qty))
        self._telemetry.next_order_qty = float(order_qty)

        open_buys = self.ledger.list_lots(("OPEN_BUY",))
        needs_cancel_reconcile = False
        for lot in list(open_buys):
            lot_id = int(lot["lot_id"])
            lot_price = float(lot["target_buy_price"])
            lot_cid = str(lot["client_buy_id"])
            out_of_zone = not (self.config.zone_low <= lot_price <= self.config.zone_high)
            signal_paused = self._telemetry.signal_value != 1
            spacing_conflict = any(
                float(h["avg_entry_price"] or 0.0) > 0.0
                and within_spacing(lot_price, float(h["avg_entry_price"]), spacing_pct, float(filters.tick_size))
                for h in held_lots
            )
            moved_up_one_step = (
                float(target_buy) > lot_price
                and not within_spacing(float(target_buy), lot_price, spacing_pct, float(filters.tick_size))
            )
            if out_of_zone or signal_paused or spacing_conflict or moved_up_one_step:
                reason = (
                    "out_of_zone"
                    if out_of_zone
                    else ("signal_paused" if signal_paused else ("spacing_conflict" if spacing_conflict else "reprice_step"))
                )
                try:
                    cancel_resp = self._cancel_order_timed(lot_cid)
                except BinanceApiError as exc:
                    if exc.code in (-2011, -2013):
                        # Order may have just filled before cancel arrived; reconcile instead of dropping the lot.
                        needs_cancel_reconcile = True
                        continue
                    raise
                exec_qty = float(cancel_resp.get("executedQty") or 0.0) if isinstance(cancel_resp, dict) else 0.0
                cancel_status = str(cancel_resp.get("status") or "").upper() if isinstance(cancel_resp, dict) else ""
                if exec_qty > 1e-9 or (cancel_status and cancel_status != "CANCELED"):
                    needs_cancel_reconcile = True
                    continue
                self.ledger.mark_buy_canceled(lot_id)
                self.ledger.log_event("BUY_REPLACED", f"Canceled resting BUY {lot_cid} @ {lot_price:.2f} ({reason})")

        if needs_cancel_reconcile:
            self.reconcile_owned_orders()
            summary = self.ledger.summary(current_price=mark_price)
            open_qty = Decimal(str(summary["bot_open_qty"]))
            committed_qty = Decimal(str(summary["bot_committed_qty"]))
            inv_ratio = min(1.0, float(open_qty / cap_qty)) if cap_qty > 0 else 1.0
            spacing_pct = float(self._spacing.current_spacing_pct(inventory_ratio=inv_ratio))
            self._telemetry.spacing_pct = spacing_pct
            held_lots = self.ledger.list_lots(("HOLDING", "OPEN_TP"))
            target_buy = self._resolve_target_buy_price(
                filters=filters,
                bid=bid,
                ask=ask,
                spacing_pct=spacing_pct,
                held_lots=held_lots,
            )
            if target_buy > 0:
                order_qty = compute_safe_order_qty(
                    price=target_buy,
                    filters=filters,
                    base_qty=Decimal(str(self.config.base_order_qty)),
                    min_notional_usdc=Decimal(str(self.config.min_notional_usdc)),
                    auto_min_notional=self.config.auto_min_notional,
                )
                self._telemetry.next_order_qty = float(order_qty)

        open_buys_after = self.ledger.list_lots(("OPEN_BUY",))
        if open_buys_after:
            self._telemetry.entry_gate_reason = f"RESTING_BUY ({open_buys_after[0]['client_buy_id']} @ {float(open_buys_after[0]['target_buy_price']):.2f})"
            return

        if self._telemetry.signal_value != 1:
            self._telemetry.entry_gate_reason = f"SIGNAL_{self._telemetry.signal_label}"
            return
        if not (self.config.zone_low <= float(target_buy) <= self.config.zone_high):
            self._telemetry.entry_gate_reason = f"OUT_OF_ZONE ({float(target_buy):.2f})"
            return
        if target_buy < lower_bound or target_buy > upper_bound:
            self._telemetry.entry_gate_reason = f"PERCENT_PRICE_WAIT ({float(target_buy):.2f})"
            return
        if committed_qty + order_qty > cap_qty + Decimal("1e-9"):
            self._telemetry.entry_gate_reason = f"CAP_REACHED ({float(committed_qty):.4f}/{float(cap_qty):.2f})"
            return

        for lot in held_lots:
            entry_p = float(lot["avg_entry_price"] or 0.0)
            if entry_p > 0.0 and within_spacing(float(target_buy), entry_p, spacing_pct, float(filters.tick_size)):
                self._telemetry.entry_gate_reason = f"SPACING_LOCK ({spacing_pct:.2f}% near {entry_p:.2f})"
                return

        cid = self.ledger.next_client_id("BUY", model_spec=self.config.signal_spec, price=target_buy)
        # Persist BUY intent before exchange POST so timeout/crash cannot cause duplicate orders.
        lot_id = self.ledger.create_buy_lot(
            client_buy_id=cid,
            buy_order_id="",
            price=float(target_buy),
            qty=float(order_qty),
            model_spec=self.config.signal_spec,
        )
        try:
            resp = self._place_order_timed(
                side="BUY",
                qty=order_qty,
                price=target_buy,
                client_order_id=cid,
                time_in_force=self.config.time_in_force,
                reduce_only=False,
            )
        except BinanceApiError as exc:
            if self._is_deterministic_order_reject(exc):
                self.ledger.mark_buy_canceled(lot_id)
            if exc.code == -5022:
                self._telemetry.entry_gate_reason = f"GTX_POST_ONLY_RETRY ({float(target_buy):.2f})"
                self.ledger.log_event("GTX_RETRY_BUY", f"BUY {target_buy} rejected GTX post-only; retry next tick", level="WARN")
                return
            raise
        self.ledger.update_buy_order_id(lot_id, str(resp.get("orderId") or ""))
        self._telemetry.entry_gate_reason = f"BUY_PLACED ({cid} @ {float(target_buy):.2f})"
        self.ledger.log_event(
            "BUY_PLACED",
            f"Placed LIMIT {self.config.time_in_force} BUY {order_qty} ETH @ {target_buy} ({cid})",
        )

    def refresh_readonly(self, *, force_full: bool = False) -> dict[str, Any]:
        """Parallel fast-path market/order refresh with cadence gating for heavy klines/account calls."""
        with self._lock:
            t0 = time.perf_counter()
            if self._filters is None:
                self._filters = self.client.fetch_symbol_filters()

            now_mono = time.monotonic()
            now_ms = self._clock_ms()
            due_klines = force_full or (not self._warmed_up) or ((now_mono - self._last_klines_mono) >= 15.0)
            due_account = force_full or (not self._warmed_up) or ((now_mono - self._last_account_mono) >= self.config.account_refresh_sec)

            t_fast = time.perf_counter()
            f_book = self._executor.submit(self.client.fetch_book_ticker)
            f_mark = self._executor.submit(self.client.fetch_mark_price)
            f_open = self._executor.submit(self.client.fetch_owned_open_orders)
            f_bars = (
                self._executor.submit(self.client.fetch_klines, "1m", 1000 if not self._warmed_up else 60)
                if due_klines
                else None
            )
            f_acct = self._executor.submit(self.client.fetch_account_summary) if due_account else None

            bid, ask = f_book.result()
            mark_price = f_mark.result()
            owned_open = f_open.result()
            self._telemetry.fast_poll_ms = round((time.perf_counter() - t_fast) * 1000.0, 2)

            if f_bars is not None:
                bars = f_bars.result()
                self._ingest_closed_bars(bars)
                self._last_klines_mono = now_mono
            if f_acct is not None:
                self._telemetry.account = f_acct.result()
                self._last_account_mono = now_mono
                if self.guardian.config.enabled:
                    self.guardian.evaluate_and_act(self._telemetry.account)
                else:
                    self.guardian.refresh_options_balance(force=False)

            self._warmed_up = True
            self._telemetry.warmed_up = True

            if mark_price <= 0:
                mark_price = (bid + ask) / 2.0

            _, changed = self.reconcile_owned_orders(owned_open=owned_open)
            if changed and not due_account:
                self._telemetry.account = self.client.fetch_account_summary()
                self._last_account_mono = time.monotonic()

            self._telemetry.best_bid = bid
            self._telemetry.best_ask = ask
            self._telemetry.mark_price = mark_price
            inv_ratio = self._current_inventory_ratio()
            cur_sp = float(self._spacing.current_spacing_pct(inv_ratio))
            self._telemetry.spacing_pct = cur_sp
            self._telemetry.effective_tp_pct = round(self._compute_effective_tp_pct(cur_sp, inv_ratio), 4)
            self._telemetry.last_tick_utc = time.strftime("%Y-%m-%dT%H:%M:%SZ", time.gmtime())
            self.ledger.record_equity_snapshot(
                ts_ms=now_ms,
                eth_price=mark_price,
                max_open_qty=self.config.max_open_qty,
                zone_low=self.config.zone_low,
                zone_high=self.config.zone_high,
                force=changed,
            )
            self._telemetry.last_loop_ms = round((time.perf_counter() - t0) * 1000.0, 2)
            return self.snapshot()

    def tick_once(self) -> dict[str, Any]:
        """Run one fast cycle: parallel poll + reconcile + Limit GTX TP/BUY execution."""
        with self._lock:
            t0 = time.perf_counter()
            self.refresh_readonly()
            if not self._running:
                self._telemetry.entry_gate_reason = "PAUSED"
                return self.snapshot()
            filters = self._filters
            assert filters is not None
            bid = self._telemetry.best_bid
            ask = self._telemetry.best_ask
            mark = self._telemetry.mark_price
            lower_bound, upper_bound = self._percent_price_bounds(mark, filters)

            prev_lots_sig = (
                len(self.ledger.list_lots(("OPEN_BUY",))),
                len(self.ledger.list_lots(("OPEN_TP",))),
            )
            self._sync_holding_tps(
                filters=filters,
                bid=bid,
                ask=ask,
                mark_price=mark,
                lower_bound=lower_bound,
                upper_bound=upper_bound,
            )
            self._sync_buy_grid(
                filters=filters,
                bid=bid,
                ask=ask,
                mark_price=mark,
                lower_bound=lower_bound,
                upper_bound=upper_bound,
            )
            new_lots_sig = (
                len(self.ledger.list_lots(("OPEN_BUY",))),
                len(self.ledger.list_lots(("OPEN_TP",))),
            )
            if new_lots_sig != prev_lots_sig:
                self._telemetry.owned_open_orders = self.client.fetch_owned_open_orders()
            self._telemetry.last_loop_ms = round((time.perf_counter() - t0) * 1000.0, 2)
            return self.snapshot()

    def cancel_all_owned_orders(self) -> dict[str, Any]:
        """Cancel ONLY open orders matching `client_prefix` concurrently (never bulk cancelAllOpenOrders)."""
        with self._lock:
            t0 = time.perf_counter()
            owned = self.client.fetch_owned_open_orders()
            cids = [
                str(o.get("clientOrderId") or "")
                for o in owned
                if str(o.get("clientOrderId") or "").startswith(self.config.client_prefix)
            ]

            def _cancel_one(cid: str) -> str | None:
                try:
                    self._cancel_order_timed(cid)
                    return cid
                except BinanceApiError as exc:
                    if exc.code in (-2011, -2013):
                        return None
                    raise

            canceled_ids: list[str] = []
            if cids:
                futures = [self._executor.submit(_cancel_one, cid) for cid in cids]
                for fut in futures:
                    res = fut.result()
                    if res:
                        canceled_ids.append(res)

            # Reconcile against exchange state rather than blindly canceling lots so fills racing with cancel are preserved.
            remaining_open, _ = self.reconcile_owned_orders()
            self._telemetry.owned_open_orders = remaining_open
            elapsed_ms = round((time.perf_counter() - t0) * 1000.0, 2)
            self.ledger.log_event(
                "CANCELED_OWNED_ORDERS",
                f"Canceled {len(canceled_ids)} Z1-owned orders in {elapsed_ms:.1f}ms (foreign orders untouched)",
            )
            return {"canceled_count": len(canceled_ids), "canceled_ids": canceled_ids, "elapsed_ms": elapsed_ms}

    def snapshot(self) -> dict[str, Any]:
        with self._lock:
            ref_price = self._telemetry.mark_price or self._telemetry.last_price
            bot_summary = self.ledger.summary(current_price=ref_price)
            analytics = self.ledger.analytics(
                current_price=ref_price,
                max_open_qty=self.config.max_open_qty,
                zone_low=self.config.zone_low,
                zone_high=self.config.zone_high,
            )
            return {
                "config": self.config.to_dict(),
                "telemetry": {
                    "running": self._telemetry.running,
                    "warmed_up": self._telemetry.warmed_up,
                    "position_mode": self._telemetry.position_mode,
                    "last_tick_utc": self._telemetry.last_tick_utc,
                    "last_bar_open_ms": self._telemetry.last_bar_open_ms,
                    "last_price": self._telemetry.last_price,
                    "mark_price": self._telemetry.mark_price,
                    "best_bid": self._telemetry.best_bid,
                    "best_ask": self._telemetry.best_ask,
                    "signal_value": self._telemetry.signal_value,
                    "signal_label": self._telemetry.signal_label,
                    "spacing_pct": self._telemetry.spacing_pct,
                    "effective_tp_pct": self._telemetry.effective_tp_pct,
                    "next_order_qty": self._telemetry.next_order_qty,
                    "entry_gate_reason": self._telemetry.entry_gate_reason,
                    "deferred_tp_count": self._telemetry.deferred_tp_count,
                    "fast_poll_ms": self._telemetry.fast_poll_ms,
                    "last_loop_ms": self._telemetry.last_loop_ms,
                    "last_order_send_ms": self._telemetry.last_order_send_ms,
                    "avg_order_send_ms": self._telemetry.avg_order_send_ms,
                    "last_order_cancel_ms": self._telemetry.last_order_cancel_ms,
                    "avg_order_cancel_ms": self._telemetry.avg_order_cancel_ms,
                    "last_error": self._telemetry.last_error,
                },
                "account": dict(self._telemetry.account),
                "bot_ledger": bot_summary,
                "analytics": analytics,
                "owned_open_orders": list(self._telemetry.owned_open_orders),
                "early_exit_lots": sorted(self.ledger.get_early_exit_lots().keys()),
                "margin_guardian": self.guardian.snapshot(),
                "lots": self.ledger.list_snapshot_lots(closed_limit=250),
                "matched_trades": self.ledger.list_matched_trades(limit=120),
                "fifo_accounting": self.ledger.accounting(),
                "events": self.ledger.recent_events(limit=60),
            }
