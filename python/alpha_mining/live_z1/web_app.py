"""Local Web Dashboard & RAM-only session controller for Plan Z1 with the B-206 signal."""

from __future__ import annotations

from functools import partial
import hmac
from http import HTTPStatus
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
import json
from pathlib import Path
import secrets
import threading
import time
from typing import Any, Callable
import urllib.parse

from .engine import Z1BotConfig, Z1GridEngine
from .exchange_client import BinanceApiError, BinanceUmClient
from .ledger import Z1Ledger


class _ForbiddenError(PermissionError):
    """Raised when CSRF or Same-Origin verification fails."""


class _PayloadTooLargeError(ValueError):
    """Raised when an HTTP request body exceeds the allowed byte ceiling."""


class Z1WebController:
    """Owns the SQLite ledger, optional authenticated engine, and fast background tick loop.

    API keys/secrets remain strictly in RAM for the active logged-in session only and are
    never serialized to disk, logs, or API responses.
    """

    def __init__(
        self,
        *,
        data_dir: Path,
        client_factory: Callable[..., BinanceUmClient] | None = None,
        clock_ms_fn: Callable[[], int] | None = None,
    ) -> None:
        self.data_dir = Path(data_dir)
        self.data_dir.mkdir(parents=True, exist_ok=True)
        self.ledger = Z1Ledger(self.data_dir / "state.db")
        self._client_factory = client_factory or (lambda **kwargs: BinanceUmClient(**kwargs))
        self._clock_ms_fn = clock_ms_fn

        self._lock = threading.RLock()
        self._client: BinanceUmClient | None = None
        self._engine: Z1GridEngine | None = None
        self._account_type: str = "PORTFOLIO_MARGIN"
        self._last_config: Z1BotConfig = Z1BotConfig()
        self._session_started_utc: str = ""
        self.csrf_token: str = secrets.token_urlsafe(32)
        self._stop_worker = threading.Event()
        self._worker: threading.Thread | None = None

    @property
    def logged_in(self) -> bool:
        with self._lock:
            return self._engine is not None

    @staticmethod
    def _compute_backoff_sec(base_interval: float, error_streak: int, exc: Exception) -> float:
        """Compute bounded exponential backoff (stronger on HTTP 429/418 rate-limit responses)."""
        if error_streak <= 0:
            return max(0.15, float(base_interval))
        if isinstance(exc, BinanceApiError) and exc.status in (418, 429):
            return min(30.0, max(float(base_interval), 1.0) * (2 ** min(error_streak - 1, 5)))
        return min(15.0, max(0.15, float(base_interval)) * (2 ** min(error_streak - 1, 4)))

    def _start_worker(self) -> None:
        self._stop_worker.clear()
        if self._worker is not None and self._worker.is_alive():
            return

        def _loop() -> None:
            error_streak = 0
            while not self._stop_worker.is_set():
                engine: Z1GridEngine | None
                interval = 0.5
                with self._lock:
                    engine = self._engine
                    if engine is not None:
                        interval = max(0.15, float(engine.config.poll_interval_sec))
                wait_sec = interval
                if engine is not None:
                    try:
                        if engine.is_running:
                            engine.tick_once()
                        else:
                            engine.refresh_readonly()
                        engine.set_last_error("")
                        error_streak = 0
                    except Exception as exc:  # noqa: BLE001 - keep local loop resilient
                        error_streak += 1
                        engine.set_last_error(str(exc))
                        self.ledger.log_event("TICK_ERROR", str(exc), level="ERROR")
                        wait_sec = self._compute_backoff_sec(interval, error_streak, exc)
                self._stop_worker.wait(timeout=wait_sec)

        self._worker = threading.Thread(target=_loop, name="z1-bot-loop", daemon=True)
        self._worker.start()

    def _stop_worker_thread(self) -> None:
        self._stop_worker.set()
        worker = self._worker
        if worker is not None and worker.is_alive() and threading.current_thread() is not worker:
            worker.join(timeout=3.0)
        self._worker = None

    @staticmethod
    def _parse_bool(val: Any, default: bool) -> bool:
        if isinstance(val, bool):
            return val
        if isinstance(val, str):
            return val.strip().lower() in {"1", "true", "yes", "on"}
        return default if val is None else bool(val)

    def login(self, payload: dict[str, Any], *, start_worker: bool = True) -> dict[str, Any]:
        api_key = str(payload.get("api_key") or "").strip()
        api_secret = str(payload.get("api_secret") or "").strip()
        if not api_key or not api_secret:
            raise ValueError("กรุณากรอก API Key และ API Secret ค่ะ")

        account_type = str(payload.get("account_type") or "PORTFOLIO_MARGIN").strip().upper()
        config = Z1BotConfig(
            symbol=str(payload.get("symbol") or "ETHUSDC").strip().upper(),
            zone_low=float(payload.get("zone_low") if payload.get("zone_low") is not None else 1000.0),
            zone_high=float(payload.get("zone_high") if payload.get("zone_high") is not None else 2000.0),
            max_open_qty=float(payload.get("max_open_qty") if payload.get("max_open_qty") is not None else 0.20),
            base_order_qty=float(payload.get("base_order_qty") if payload.get("base_order_qty") is not None else 0.012),
            auto_min_notional=self._parse_bool(payload.get("auto_min_notional"), True),
            min_notional_usdc=float(payload.get("min_notional_usdc") if payload.get("min_notional_usdc") is not None else 20.5),
            tp_mode=str(payload.get("tp_mode") or "net_dyn").strip().lower(),
            tp_net_pct=float(payload.get("tp_net_pct") if payload.get("tp_net_pct") is not None else 1.5),
            tp_fee_buffer_pct=float(payload.get("tp_fee_buffer_pct") if payload.get("tp_fee_buffer_pct") is not None else 0.05),
            time_in_force=str(payload.get("time_in_force") or "GTX").strip().upper(),
            poll_interval_sec=float(payload.get("poll_interval_sec") if payload.get("poll_interval_sec") is not None else 0.5),
        )

        client = self._client_factory(
            api_key=api_key,
            api_secret=api_secret,
            account_type=account_type,
            symbol=config.symbol,
            client_prefix=config.client_prefix,
        )
        engine = Z1GridEngine(
            config=config,
            client=client,
            ledger=self.ledger,
            clock_ms_fn=self._clock_ms_fn,
        )
        engine.warmup()
        engine.refresh_readonly(force_full=True)

        with self._lock:
            self._stop_worker_thread()
            if self._engine is not None:
                self._engine.close()
            self._client = client
            self._engine = engine
            self._account_type = account_type
            self._last_config = config
            self._session_started_utc = time.strftime("%Y-%m-%dT%H:%M:%SZ", time.gmtime())
            self.ledger.log_event("LOGIN_OK", f"Connected {account_type} for {config.symbol} (RAM-only key, Keep-Alive TLS)")
            if start_worker:
                self._start_worker()
            return self.get_state()

    def start(self) -> dict[str, Any]:
        with self._lock:
            if self._engine is None:
                raise PermissionError("กรุณาเข้าสู่ระบบด้วย API Key ก่อนเริ่มทำงานค่ะ")
            self._engine.start()
            self._engine.tick_once()
            return self.get_state()

    def stop(self) -> dict[str, Any]:
        with self._lock:
            if self._engine is None:
                raise PermissionError("ยังไม่ได้เข้าสู่ระบบค่ะ")
            self._engine.stop()
            return self.get_state()

    def set_speed(self, payload: dict[str, Any]) -> dict[str, Any]:
        with self._lock:
            if self._engine is None:
                raise PermissionError("ยังไม่ได้เข้าสู่ระบบค่ะ")
            raw_sec = payload.get("poll_interval_sec")
            sec = 0.5 if raw_sec is None else float(raw_sec)
            self._engine.set_poll_interval(sec)
            self._last_config = self._engine.config
            return self.get_state()

    def set_sizing(self, payload: dict[str, Any]) -> dict[str, Any]:
        with self._lock:
            if self._engine is None:
                raise PermissionError("ยังไม่ได้เข้าสู่ระบบค่ะ")
            use_min = self._parse_bool(payload.get("auto_min_notional"), self._engine.config.auto_min_notional)
            raw_base = payload.get("base_order_qty")
            raw_not = payload.get("min_notional_usdc")
            raw_tp_mode = payload.get("tp_mode")
            raw_tp_net = payload.get("tp_net_pct")
            self._engine.set_sizing(
                auto_min_notional=use_min,
                base_order_qty=None if raw_base is None else float(raw_base),
                min_notional_usdc=None if raw_not is None else float(raw_not),
                tp_mode=None if raw_tp_mode is None else str(raw_tp_mode),
                tp_net_pct=None if raw_tp_net is None else float(raw_tp_net),
            )
            self._last_config = self._engine.config
            return self.get_state()

    def cancel_owned(self) -> dict[str, Any]:
        with self._lock:
            if self._engine is None:
                raise PermissionError("ยังไม่ได้เข้าสู่ระบบค่ะ")
            result = self._engine.cancel_all_owned_orders()
            self._engine.refresh_readonly(force_full=True)
            return {"cancel_result": result, "state": self.get_state()}

    def early_exit_lots(self, payload: dict[str, Any]) -> dict[str, Any]:
        with self._lock:
            if self._engine is None:
                raise PermissionError("ยังไม่ได้เข้าสู่ระบบค่ะ")
            raw_ids = payload.get("lot_ids")
            lot_ids = [int(x) for x in raw_ids] if isinstance(raw_ids, list) else None
            raw_pct = payload.get("min_profit_pct")
            min_pct = 0.05 if raw_pct is None else float(raw_pct)
            result = self._engine.request_early_exit(lot_ids, min_profit_pct=min_pct)
            if self._engine.is_running:
                self._engine.tick_once()
            else:
                self._engine.refresh_readonly(force_full=True)
            return {"early_exit_result": result, "state": self.get_state()}

    def refresh_once(self) -> dict[str, Any]:
        with self._lock:
            if self._engine is None:
                raise PermissionError("ยังไม่ได้เข้าสู่ระบบค่ะ")
            if self._engine.is_running:
                self._engine.tick_once()
            else:
                self._engine.refresh_readonly(force_full=True)
            return self.get_state()

    def update_guardian_config(self, payload: dict[str, Any]) -> dict[str, Any]:
        with self._lock:
            if self._engine is None:
                raise PermissionError("ยังไม่ได้เข้าสู่ระบบค่ะ")
            self._engine.guardian.update_config(payload)
            self._engine.guardian.refresh_options_balance(force=True)
            return self.get_state()

    def trigger_guardian_transfer(self, payload: dict[str, Any]) -> dict[str, Any]:
        with self._lock:
            if self._engine is None:
                raise PermissionError("ยังไม่ได้เข้าสู่ระบบค่ะ")
            raw_amt = payload.get("amount")
            amt = None if raw_amt is None else float(raw_amt)
            acct = self._engine.client.fetch_account_summary()
            res = self._engine.guardian.evaluate_and_act(acct, force_manual=True, manual_amount=amt)
            self._engine.refresh_readonly(force_full=True)
            return {"guardian_result": res, "state": self.get_state()}

    def logout(self) -> dict[str, Any]:
        with self._lock:
            self._stop_worker_thread()
            if self._engine is not None:
                self._engine.close()
            self._engine = None
            self._client = None
            self._session_started_utc = ""
            self.ledger.log_event("LOGOUT", "Cleared API credentials from RAM")
            return self.get_state()

    def shutdown(self) -> None:
        self.logout()
        self.ledger.close()

    def get_state(self) -> dict[str, Any]:
        with self._lock:
            if self._engine is not None:
                snap = self._engine.snapshot()
                snap["logged_in"] = True
                snap["account_type"] = self._account_type
                snap["session_started_utc"] = self._session_started_utc
                return snap
            analytics = self.ledger.analytics(
                current_price=0.0,
                max_open_qty=self._last_config.max_open_qty,
                zone_low=self._last_config.zone_low,
                zone_high=self._last_config.zone_high,
            )
            return {
                "logged_in": False,
                "account_type": self._account_type,
                "session_started_utc": "",
                "config": self._last_config.to_dict(),
                "telemetry": {
                    "running": False,
                    "warmed_up": False,
                    "position_mode": "UNKNOWN",
                    "last_tick_utc": "",
                    "last_bar_open_ms": 0,
                    "last_price": 0.0,
                    "mark_price": 0.0,
                    "best_bid": 0.0,
                    "best_ask": 0.0,
                    "signal_value": 0,
                    "signal_label": "DISCONNECTED",
                    "spacing_pct": 0.2,
                    "next_order_qty": 0.012,
                    "entry_gate_reason": "LOGIN_REQUIRED",
                    "deferred_tp_count": 0,
                    "fast_poll_ms": 0.0,
                    "last_loop_ms": 0.0,
                    "last_order_send_ms": 0.0,
                    "avg_order_send_ms": 0.0,
                    "last_order_cancel_ms": 0.0,
                    "avg_order_cancel_ms": 0.0,
                    "last_error": "",
                },
                "account": {},
                "bot_ledger": self.ledger.summary(0.0),
                "analytics": analytics,
                "owned_open_orders": [],
                "early_exit_lots": sorted(self.ledger.get_early_exit_lots().keys()),
                "lots": self.ledger.list_lots()[:250],
                "matched_trades": self.ledger.list_matched_trades(limit=120),
                "fifo_accounting": self.ledger.accounting(),
                "events": self.ledger.recent_events(limit=60),
            }


def render_dashboard_html(csrf_token: str = "") -> str:
    """Return 100% self-contained single-page HTML dashboard (zero external CDN)."""
    csrf_literal = json.dumps(str(csrf_token))
    html = """<!doctype html>
<html lang="th">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<title>Plan Z1 · B-206 signal · Hooke spring 5m</title>
<style>
  :root {
    --bg: #0b0f17;
    --panel: #131a26;
    --panel2: #192232;
    --border: #263248;
    --text: #e6edf7;
    --muted: #93a4bd;
    --accent: #38bdf8;
    --green: #22c55e;
    --red: #ef4444;
    --amber: #f59e0b;
    --violet: #a78bfa;
    --mono: ui-monospace, SFMono-Regular, Menlo, Monaco, Consolas, monospace;
  }
  * { box-sizing: border-box; }
  body {
    margin: 0; padding: 0;
    background: radial-gradient(circle at top right, #162238 0%, var(--bg) 55%);
    color: var(--text);
    font-family: -apple-system, BlinkMacSystemFont, "Segoe UI", Roboto, "Noto Sans Thai", sans-serif;
    min-height: 100vh;
  }
  .wrap { max-width: 1360px; margin: 0 auto; padding: 18px; }
  .card {
    background: var(--panel);
    border: 1px solid var(--border);
    border-radius: 14px;
    padding: 16px;
    box-shadow: 0 12px 30px rgba(0,0,0,0.28);
  }
  h1, h2, h3 { margin: 0 0 8px 0; font-weight: 700; }
  .sub { color: var(--muted); font-size: 13px; line-height: 1.5; }
  .hidden { display: none !important; }
  .grid-2 { display: grid; grid-template-columns: repeat(2, minmax(0, 1fr)); gap: 14px; }
  .grid-3 { display: grid; grid-template-columns: repeat(3, minmax(0, 1fr)); gap: 14px; }
  .grid-4 { display: grid; grid-template-columns: repeat(4, minmax(0, 1fr)); gap: 12px; }
  .grid-5 { display: grid; grid-template-columns: repeat(5, minmax(0, 1fr)); gap: 12px; }
  @media (max-width: 1180px) { .grid-5, .grid-4, .grid-3, .grid-2 { grid-template-columns: 1fr; } }
  .badge {
    display: inline-flex; align-items: center; gap: 6px;
    padding: 4px 10px; border-radius: 999px; font-size: 12px; font-weight: 600;
    background: var(--panel2); border: 1px solid var(--border);
  }
  .badge.run { border-color: rgba(34,197,94,0.45); color: #86efac; background: rgba(34,197,94,0.12); }
  .badge.stop { border-color: rgba(245,158,11,0.45); color: #fcd34d; background: rgba(245,158,11,0.12); }
  .badge.iso { border-color: rgba(56,189,248,0.45); color: #7dd3fc; background: rgba(56,189,248,0.12); }
  .badge.fast { border-color: rgba(167,139,250,0.45); color: #ddd6fe; background: rgba(167,139,250,0.12); }
  .btn {
    border: 1px solid var(--border); background: var(--panel2); color: var(--text);
    padding: 9px 14px; border-radius: 10px; font-weight: 600; font-size: 13px;
    cursor: pointer; transition: 0.15s ease;
  }
  .btn:hover { border-color: var(--accent); }
  .btn:disabled { opacity: 0.48; cursor: not-allowed; }
  .btn-primary { background: linear-gradient(135deg, #0284c7, #2563eb); border-color: #38bdf8; }
  .btn-start { background: linear-gradient(135deg, #16a34a, #15803d); border-color: #22c55e; }
  .btn-stop { background: linear-gradient(135deg, #d97706, #b45309); border-color: #f59e0b; }
  .btn-danger { background: rgba(239,68,68,0.15); border-color: rgba(239,68,68,0.5); color: #fca5a5; }
  .tab-btn {
    border: 1px solid var(--border); background: var(--panel2); color: var(--muted);
    padding: 7px 14px; border-radius: 9px; font-weight: 600; font-size: 13px; cursor: pointer;
  }
  .tab-btn.active { background: rgba(56,189,248,0.16); color: #7dd3fc; border-color: #38bdf8; }
  .field { margin-bottom: 12px; }
  .field label { display: block; font-size: 12px; color: var(--muted); margin-bottom: 5px; font-weight: 600; }
  .field input, .field select, .speed-sel {
    width: 100%; padding: 9px 11px; border-radius: 9px;
    border: 1px solid var(--border); background: #0d131d; color: var(--text);
    font-size: 13px; font-family: var(--mono);
  }
  .speed-sel { width: auto; padding: 6px 10px; }
  .metric-label { font-size: 12px; color: var(--muted); }
  .metric-val { font-size: 20px; font-weight: 700; font-family: var(--mono); margin-top: 4px; }
  .metric-sub { font-size: 12px; color: var(--muted); margin-top: 4px; font-family: var(--mono); }
  .pos { color: var(--green); }
  .neg { color: var(--red); }
  .topbar {
    display: flex; flex-wrap: wrap; gap: 12px; justify-content: space-between;
    align-items: center; margin-bottom: 12px;
  }
  .speedbar {
    display: flex; flex-wrap: wrap; gap: 14px; justify-content: space-between;
    align-items: center; margin-bottom: 14px; padding: 10px 16px;
    font-family: var(--mono); font-size: 12px;
  }
  .btn-row { display: flex; flex-wrap: wrap; gap: 8px; align-items: center; }
  .alert {
    padding: 10px 14px; border-radius: 10px; font-size: 13px; margin-bottom: 14px;
    border: 1px solid rgba(239,68,68,0.45); background: rgba(239,68,68,0.12); color: #fecaca;
  }
  .progress-track {
    width: 100%; height: 8px; background: #0d131d; border-radius: 999px; overflow: hidden;
    border: 1px solid var(--border); margin-top: 8px;
  }
  .progress-fill { height: 100%; background: linear-gradient(90deg, #38bdf8, #22c55e); width: 0%; transition: width 0.25s; }
  .panel-hdr { display: flex; justify-content: space-between; align-items: baseline; gap: 8px; margin-bottom: 8px; }
  .panel-title { font-size: 13px; font-weight: 700; color: var(--text); }
  .panel-sub { font-size: 11px; color: var(--muted); font-family: var(--mono); }
  .canvas-box { width: 100%; height: 185px; position: relative; }
  .canvas-box canvas { width: 100%; height: 100%; display: block; }
  table { width: 100%; border-collapse: collapse; font-size: 12px; }
  th, td { padding: 8px 9px; border-bottom: 1px solid var(--border); text-align: left; font-family: var(--mono); white-space: nowrap; }
  th { color: var(--muted); font-size: 11px; text-transform: uppercase; letter-spacing: 0.04em; }
  .log-list {
    max-height: 260px; overflow-y: auto; font-family: var(--mono); font-size: 12px;
    background: #0c111a; border: 1px solid var(--border); border-radius: 10px; padding: 10px;
  }
  .log-item { padding: 4px 0; border-bottom: 1px dashed rgba(38,50,72,0.55); }
</style>
</head>
<body>
<div class="wrap">
  <div id="loginView" class="card" style="max-width:720px;margin:24px auto;">
    <div style="display:flex;justify-content:space-between;align-items:center;gap:10px;margin-bottom:10px;">
      <div>
        <h2>Plan Z1 · B-206 signal · Hooke spring 5m</h2>
        <div class="sub">ETHUSDC Perpetual · โซน 1,000–2,000 · Cap 0.20 ETH · Keep-Alive Limit Post-Only (GTX)</div>
      </div>
      <span class="badge iso">MANAGED_ONLY</span>
    </div>
    <p class="sub" style="margin-bottom:16px;">
      ระบบแยกอิสระ 100%: ไม่ยุ่งกับออเดอร์อื่น, ใช้ HTTP/1.1 Keep-Alive TLS คู่ Parallel I/O เพื่อส่งและถอด Limit ได้ไว,
      และเก็บ API Key ใน RAM เฉพาะเซสชันเท่านั้นค่ะ
    </p>
    <div id="loginErr" class="alert hidden"></div>
    <form id="loginForm">
      <div class="grid-3">
        <div class="field">
          <label>Account Mode</label>
          <select id="accountType">
            <option value="PORTFOLIO_MARGIN">Binance Portfolio Margin (PAPI)</option>
            <option value="STANDARD">Binance Standard USD-M (FAPI)</option>
            <option value="TESTNET">Binance USD-M Testnet</option>
          </select>
        </div>
        <div class="field">
          <label>โหมดขนาดไม้ (Order Sizing Mode)</label>
          <select id="autoMinNotional">
            <option value="true">Min Notional (USDC)</option>
            <option value="false">Base Lot (ETH)</option>
          </select>
        </div>
        <div class="field">
          <label>ความเร็วส่ง / ถอดออเดอร์ (Fast Loop)</label>
          <select id="pollInterval">
            <option value="0.25">0.25s (Ultra Fast)</option>
            <option value="0.5" selected>0.50s (Fast · แนะนำ)</option>
            <option value="1.0">1.00s (Standard)</option>
            <option value="2.0">2.00s (Calm)</option>
          </select>
        </div>
      </div>
      <div class="field"><label>Binance API Key</label><input id="apiKey" type="text" autocomplete="off" placeholder="กรอก Binance API Key"></div>
      <div class="field"><label>Binance API Secret</label><input id="apiSecret" type="password" autocomplete="off" placeholder="กรอก Binance API Secret"></div>
      <div class="grid-4">
        <div class="field"><label>Symbol</label><input id="symbol" value="ETHUSDC"></div>
        <div class="field"><label>Zone Low</label><input id="zoneLow" type="number" step="1" value="1000"></div>
        <div class="field"><label>Zone High</label><input id="zoneHigh" type="number" step="1" value="2000"></div>
        <div class="field"><label>Max Bot Cap (ETH)</label><input id="maxOpenQty" type="number" step="0.01" value="0.20"></div>
      </div>
      <div class="grid-5">
        <div class="field"><label>Base Lot (ETH)</label><input id="baseOrderQty" type="number" step="0.001" value="0.012"></div>
        <div class="field"><label>Min Notional (USDC)</label><input id="minNotional" type="number" step="0.5" value="20.5"></div>
        <div class="field">
          <label>โหมด TP (TP Policy)</label>
          <select id="tpMode">
            <option value="net_dyn" selected>Dynamic TP (B-206 net_dyn)</option>
            <option value="fixed">Fixed TP (%)</option>
          </select>
        </div>
        <div class="field"><label>Fixed TP Target (%)</label><input id="tpNetPct" type="number" step="0.1" value="1.5"></div>
        <div class="field"><label>Maker Buffer (%)</label><input id="tpBufferPct" type="number" step="0.01" value="0.05"></div>
      </div>
      <div style="display:flex;justify-content:flex-end;margin-top:8px;">
        <button id="loginBtn" type="submit" class="btn btn-primary">เชื่อมต่อ API และเข้าสู่ Dashboard</button>
      </div>
    </form>
  </div>

  <div id="dashView" class="hidden">
    <div class="card topbar">
      <div>
        <div style="display:flex;align-items:center;gap:8px;flex-wrap:wrap;">
          <h2 id="dashTitle" style="margin:0;">Plan Z1 · B-206 signal · ETHUSDC</h2>
          <span id="runBadge" class="badge stop">PAUSED</span>
          <span id="modeBadge" class="badge iso">PORTFOLIO_MARGIN</span>
          <span class="badge fast">Keep-Alive TLS</span>
        </div>
        <div id="marketLine" class="sub" style="margin-top:6px;">Mark: - | Bid / Ask: - | Signal: -</div>
      </div>
      <div class="btn-row">
        <button id="btnStart" class="btn btn-start" type="button">เริ่มรันบอท</button>
        <button id="btnStop" class="btn btn-stop" type="button">หยุดรันบอท</button>
        <button id="btnCancelOwned" class="btn btn-danger" type="button">ถอดเฉพาะออเดอร์บอท</button>
        <button id="btnLogout" class="btn" type="button">ออกจากระบบ</button>
      </div>
    </div>

    <div class="card speedbar">
      <div style="display:flex;gap:14px;flex-wrap:wrap;align-items:center;">
        <span style="color:var(--accent);font-weight:700;">⚡ Execution Speed:</span>
        <span id="spdPoll">Fast Poll: - ms</span>
        <span id="spdLoop">Loop Total: - ms</span>
        <span id="spdSend">Send Limit: - ms (avg - ms)</span>
        <span id="spdCancel">Cancel Order: - ms (avg - ms)</span>
      </div>
      <div style="display:flex;align-items:center;gap:8px;flex-wrap:wrap;">
        <span style="color:var(--muted);">ขนาดไม้:</span>
        <select id="liveSizeMode" class="speed-sel">
          <option value="true">Min Notional (USDC)</option>
          <option value="false">Base Lot (ETH)</option>
        </select>
        <input id="liveSizeVal" type="number" step="0.001" style="width:92px;padding:6px 8px;border-radius:9px;border:1px solid var(--border);background:#0d131d;color:var(--text);font-family:var(--mono);font-size:12px;">
        <span style="color:var(--muted);margin-left:4px;">TP:</span>
        <select id="liveTpMode" class="speed-sel">
          <option value="net_dyn">Dynamic (net_dyn)</option>
          <option value="fixed">Fixed (%)</option>
        </select>
        <input id="liveTpPct" type="number" step="0.1" style="width:68px;padding:6px 8px;border-radius:9px;border:1px solid var(--border);background:#0d131d;color:var(--text);font-family:var(--mono);font-size:12px;">
        <button id="btnSaveSizing" class="btn" style="padding:6px 10px;font-size:12px;" type="button">บันทึกค่า</button>
        <span style="color:var(--muted);margin-left:6px;">Loop:</span>
        <select id="liveSpeedSel" class="speed-sel">
          <option value="0.25">0.25s Ultra Fast</option>
          <option value="0.5">0.50s Fast</option>
          <option value="1">1.00s Normal</option>
          <option value="2">2.00s Calm</option>
        </select>
      </div>
    </div>

    <div id="dashErr" class="alert hidden"></div>

    <div class="grid-5" style="margin-bottom:14px;">
      <div class="card"><div class="metric-label">Exchange Equity / Wallet</div><div id="accEquity" class="metric-val">-</div><div id="accWalletLine" class="metric-sub">-</div></div>
      <div class="card"><div class="metric-label">Available / Exchange ETH Pos</div><div id="accAvail" class="metric-val">-</div><div id="accPosLine" class="metric-sub">-</div></div>
      <div class="card">
        <div class="metric-label">Bot Open / Cap (Capital Util)</div>
        <div id="botQty" class="metric-val">0.000 / 0.200</div>
        <div class="progress-track"><div id="capFill" class="progress-fill"></div></div>
        <div id="botUtilLine" class="metric-sub">-</div>
      </div>
      <div class="card"><div class="metric-label">Bot Unrealized PnL (MTM)</div><div id="botUpnl" class="metric-val">+0.00 USDC</div><div id="botMtmLine" class="metric-sub">Total MTM: +0.00 USDC</div></div>
      <div class="card"><div class="metric-label">Bot Realized CF &amp; Beta vs ETH</div><div id="botRealized" class="metric-val">+0.00 USDC</div><div id="botBetaLine" class="metric-sub">Beta: - | Signal: -</div></div>
    </div>

    <h3 style="font-size:13px;color:var(--muted);margin:4px 0 8px 2px;">กราฟผลลัพธ์จริง (Realized CF · Benchmark · Capital Utilization · Volume · Beta)</h3>
    <div class="grid-3" style="margin-bottom:14px;">
      <div class="card">
        <div class="panel-hdr"><span class="panel-title">01 / Weekly Realized CF</span><span id="subWeekly" class="panel-sub">USDC · Bars + Mean</span></div>
        <div class="canvas-box"><canvas id="chartWeekly"></canvas></div>
      </div>
      <div class="card">
        <div class="panel-hdr"><span class="panel-title">02 / Accumulated Realized CF</span><span id="subAccCf" class="panel-sub">USDC · Closed Profit Only</span></div>
        <div class="canvas-box"><canvas id="chartAccCf"></canvas></div>
      </div>
      <div class="card">
        <div class="panel-hdr"><span class="panel-title">03 / Equity Returns vs ETH Benchmark</span><span id="subEqEth" class="panel-sub">% Bot (Sky) vs ETH (Amber) · 750 USDC</span></div>
        <div class="canvas-box"><canvas id="chartEqEth"></canvas></div>
      </div>
      <div class="card">
        <div class="panel-hdr"><span class="panel-title">04 / Capital Utilization</span><span id="subCapUtil" class="panel-sub">USDC · Inv Cost + Pending</span></div>
        <div class="canvas-box"><canvas id="chartCapUtil"></canvas></div>
      </div>
      <div class="card">
        <div class="panel-hdr"><span class="panel-title">05 / Executed Trading Volume</span><span id="subVol" class="panel-sub">ETH BUY/SELL + USDC Turnover</span></div>
        <div class="canvas-box"><canvas id="chartVolume"></canvas></div>
      </div>
      <div class="card">
        <div class="panel-hdr"><span class="panel-title">06 / Beta &amp; ETH Correlation</span><span id="subBeta" class="panel-sub">Beta &amp; Exposure Telemetry</span></div>
        <div id="betaBox" style="padding-top:6px;">
          <div class="grid-2" style="gap:10px;margin-bottom:10px;">
            <div style="background:#0d131d;border:1px solid var(--border);border-radius:10px;padding:10px;">
              <div class="metric-label">Realized Beta vs ETH</div>
              <div id="kpiRealBeta" class="metric-val" style="color:var(--amber);">0.000</div>
              <div id="kpiSamples" class="metric-sub">0 samples</div>
            </div>
            <div style="background:#0d131d;border:1px solid var(--border);border-radius:10px;padding:10px;">
              <div class="metric-label">Instant Exposure Beta</div>
              <div id="kpiInstBeta" class="metric-val" style="color:var(--violet);">0.000</div>
              <div id="kpiCorr" class="metric-sub">Corr: 0.000</div>
            </div>
          </div>
          <div id="kpiVolFees" class="metric-sub" style="line-height:1.7;">-</div>
        </div>
      </div>
    </div>

    <div class="card" style="margin-bottom:14px;">
      <div style="display:flex;justify-content:space-between;align-items:center;flex-wrap:wrap;gap:10px;margin-bottom:10px;">
        <div style="display:flex;align-items:center;gap:8px;flex-wrap:wrap;">
          <h3 style="margin:0;font-size:15px;">🛡️ Margin Guardian (Option → Future / PM Auto Top-Up)</h3>
          <span id="mgBadge" class="badge stop">DISABLED · DRY-RUN</span>
          <span id="mgRoute" class="badge iso">ROUTE: -</span>
        </div>
        <div id="mgStatusLine" class="sub" style="font-family:var(--mono);font-size:12px;">Option Avail: - | uniMMR: - | Used Today: $0 / $500</div>
      </div>
      <div style="display:flex;flex-wrap:wrap;gap:8px;align-items:flex-end;margin-bottom:10px;">
        <div class="field" style="margin:0;width:110px;"><label>Auto Guardian</label><select id="mgEnabled"><option value="false">ปิด (OFF)</option><option value="true">เปิด (ON)</option></select></div>
        <div class="field" style="margin:0;width:140px;"><label>โหมดการทำงาน</label><select id="mgDryRun"><option value="true">DRY-RUN (จำลอง)</option><option value="false">LIVE (โอนเงินจริง)</option></select></div>
        <div class="field" style="margin:0;width:85px;"><label>Asset</label><select id="mgAsset"><option value="USDT">USDT</option><option value="USDC">USDC</option></select></div>
        <div class="field" style="margin:0;width:95px;"><label>Min uniMMR</label><input id="mgMinMmr" type="number" step="0.1" value="2.5"></div>
        <div class="field" style="margin:0;width:105px;"><label>Min Avail ($)</label><input id="mgMinAvail" type="number" step="10" value="100"></div>
        <div class="field" style="margin:0;width:100px;"><label>เติม/ครั้ง ($)</label><input id="mgAmt" type="number" step="10" value="100"></div>
        <div class="field" style="margin:0;width:105px;"><label>กันไว้ Option ($)</label><input id="mgReserve" type="number" step="10" value="50"></div>
        <div class="field" style="margin:0;width:105px;"><label>เพดาน/วัน ($)</label><input id="mgDailyCap" type="number" step="50" value="500"></div>
        <div class="field" style="margin:0;width:95px;"><label>Cooldown (s)</label><input id="mgCooldown" type="number" step="30" value="300"></div>
        <button id="btnMgSave" class="btn btn-primary" style="padding:8px 12px;font-size:12px;" type="button">บันทึก Guardian</button>
        <button id="btnMgNow" class="btn btn-stop" style="padding:8px 12px;font-size:12px;" type="button">เติมด่วนตอนนี้</button>
      </div>
      <div id="mgHistWrap" style="overflow-x:auto;max-height:140px;">
        <table>
          <thead><tr><th>เวลา (UTC)</th><th>โหมด</th><th>เส้นทาง</th><th>จำนวน</th><th>เหตุผล</th><th>สถานะ</th></tr></thead>
          <tbody id="mgBody"></tbody>
        </table>
      </div>
    </div>

    <div class="card">
      <div style="display:flex;justify-content:space-between;align-items:center;flex-wrap:wrap;gap:10px;margin-bottom:12px;">
        <div style="display:flex;gap:8px;flex-wrap:wrap;">
          <button id="tabActive" class="tab-btn active" type="button">Active Order</button>
          <button id="tabOrdering" class="tab-btn" type="button">Ordering</button>
          <button id="tabHistory" class="tab-btn" type="button">History</button>
          <button id="tabEvents" class="tab-btn" type="button">Event Log</button>
        </div>
        <span id="ledgerBadge" class="badge">0 Active · 0 Ordering · 0 Closed</span>
      </div>

      <div id="paneActive" style="overflow-x:auto;">
        <div style="display:flex;justify-content:space-between;align-items:center;flex-wrap:wrap;gap:8px;margin-bottom:10px;">
          <span class="sub">ไม้ที่ถือครองอยู่จริงในพอร์ต (HOLDING / OPEN_TP) · คลิก "ปิด Limit (&gt;ทุน)" เพื่อตั้งขายชิด Ask เหนือทุน</span>
          <button id="btnEarlyExitRecovered" class="btn" type="button">ปิด Limit ไม้เกิน/กู้คืน (&gt;ทุน)</button>
        </div>
        <table>
          <thead>
            <tr><th>Lot</th><th>Entry Time</th><th>Model</th><th>Entry Price</th><th>Qty (ETH)</th><th>TP (GTX)</th><th>Unrealized / Realized PnL</th><th>Buy / Sell Client Order ID</th><th>Action</th></tr>
          </thead>
          <tbody id="activeBody"></tbody>
        </table>
      </div>

      <div id="paneOrdering" class="hidden" style="overflow-x:auto;">
        <table>
          <thead>
            <tr><th>Side</th><th>Order Price</th><th>Qty (ETH)</th><th>Notional (USDC)</th><th>Type / TIF</th><th>Status</th><th>Client Order ID</th></tr>
          </thead>
          <tbody id="orderingBody"></tbody>
        </table>
      </div>

      <div id="paneHistory" class="hidden" style="overflow-x:auto;">
        <table>
          <thead>
            <tr><th>Lot</th><th>Entry Time</th><th>Exit Time</th><th>Model</th><th>Entry Price</th><th>Exit Price</th><th>Qty (ETH)</th><th>Fees</th><th>Realized Cashflow (USDC)</th><th>Buy / Sell Client Order ID</th></tr>
          </thead>
          <tbody id="historyBody"></tbody>
        </table>
      </div>

      <div id="paneEvents" class="hidden">
        <div id="eventLog" class="log-list"></div>
      </div>
    </div>
  </div>
</div>

<script>
(function () {
  var CSRF_TOKEN = __Z1_CSRF_TOKEN__;
  var activeTab = "active";
  var sizingDirty = false;
  var guardianDirty = false;
  function $(id) { return document.getElementById(id); }
  function esc(v) {
    return String(v == null ? "" : v)
      .replace(/&/g, "&amp;")
      .replace(/</g, "&lt;")
      .replace(/>/g, "&gt;")
      .replace(/"/g, "&quot;");
  }
  function fmt(n, d) {
    var x = Number(n);
    if (!isFinite(x)) return "-";
    return x.toFixed(d == null ? 2 : d);
  }
  function fmtTs(v) {
    var s = String(v == null ? "" : v).trim();
    if (!s) return "-";
    return s.replace(/\\.\\d+/, "").replace("T", " ").replace(/Z$/, "");
  }
  function showErr(elId, msg) {
    var el = $(elId);
    if (!msg) { el.classList.add("hidden"); el.textContent = ""; return; }
    el.textContent = msg;
    el.classList.remove("hidden");
  }
  async function api(url, opts) {
    var reqOpts = Object.assign({}, opts || {});
    var method = String(reqOpts.method || "GET").toUpperCase();
    if (method !== "GET" && method !== "HEAD") {
      reqOpts.headers = Object.assign({}, reqOpts.headers || {}, { "X-Z1-CSRF": CSRF_TOKEN });
    }
    var res = await fetch(url, reqOpts);
    var data = {};
    try { data = await res.json(); } catch (e) {}
    if (!res.ok) { throw new Error(data.error || ("HTTP " + res.status)); }
    return data;
  }

  function prepCanvas(canvasId) {
    var c = $(canvasId);
    if (!c) return null;
    var rect = c.parentNode.getBoundingClientRect();
    var w = Math.max(240, Math.floor(rect.width || 320));
    var h = Math.max(150, Math.floor(rect.height || 180));
    var dpr = window.devicePixelRatio || 1;
    c.width = w * dpr;
    c.height = h * dpr;
    var ctx = c.getContext("2d");
    ctx.scale(dpr, dpr);
    ctx.clearRect(0, 0, w, h);
    return { ctx: ctx, w: w, h: h };
  }

  function drawEmpty(ctx, w, h, label) {
    ctx.fillStyle = "#64748b";
    ctx.font = "12px ui-monospace, monospace";
    ctx.textAlign = "center";
    ctx.fillText(label, w / 2, h / 2);
  }

  function drawLineSeries(canvasId, seriesList, emptyText) {
    var box = prepCanvas(canvasId);
    if (!box) return;
    var ctx = box.ctx, w = box.w, h = box.h;
    var padL = 48, padR = 12, padT = 14, padB = 22;
    var vals = [];
    for (var i = 0; i < seriesList.length; i++) {
      var pts = seriesList[i].points || [];
      for (var j = 0; j < pts.length; j++) {
        if (isFinite(pts[j].y)) vals.push(pts[j].y);
      }
    }
    if (vals.length === 0) { drawEmpty(ctx, w, h, emptyText); return; }
    var minY = Math.min.apply(null, vals);
    var maxY = Math.max.apply(null, vals);
    if (Math.abs(maxY - minY) < 1e-9) { minY -= 1; maxY += 1; }
    var spanY = maxY - minY;
    var plotW = w - padL - padR, plotH = h - padT - padB;

    ctx.strokeStyle = "#243044";
    ctx.lineWidth = 1;
    for (var g = 0; g <= 3; g++) {
      var gy = padT + (plotH * g / 3);
      ctx.beginPath(); ctx.moveTo(padL, gy); ctx.lineTo(w - padR, gy); ctx.stroke();
      var lv = maxY - (spanY * g / 3);
      ctx.fillStyle = "#94a3b8";
      ctx.font = "10px ui-monospace, monospace";
      ctx.textAlign = "right";
      ctx.fillText(lv.toFixed(2), padL - 5, gy + 3);
    }
    if (minY < 0 && maxY > 0) {
      var zy = padT + (maxY / spanY) * plotH;
      ctx.save(); ctx.setLineDash([4, 4]); ctx.strokeStyle = "#475569";
      ctx.beginPath(); ctx.moveTo(padL, zy); ctx.lineTo(w - padR, zy); ctx.stroke();
      ctx.restore();
    }

    for (var s = 0; s < seriesList.length; s++) {
      var ser = seriesList[s];
      var spts = ser.points || [];
      if (spts.length === 0) continue;
      ctx.save();
      ctx.strokeStyle = ser.color || "#38bdf8";
      ctx.lineWidth = 2;
      if (ser.dashed) ctx.setLineDash([5, 4]);
      ctx.beginPath();
      for (var k = 0; k < spts.length; k++) {
        var px = padL + (spts.length === 1 ? plotW / 2 : (k / (spts.length - 1)) * plotW);
        var py = padT + ((maxY - spts[k].y) / spanY) * plotH;
        if (k === 0) ctx.moveTo(px, py); else ctx.lineTo(px, py);
      }
      ctx.stroke();
      if (spts.length === 1) {
        ctx.fillStyle = ser.color || "#38bdf8";
        ctx.beginPath(); ctx.arc(padL + plotW / 2, padT + ((maxY - spts[0].y) / spanY) * plotH, 3.5, 0, Math.PI * 2); ctx.fill();
      }
      ctx.restore();
    }
  }

  function drawBars(canvasId, items, meanVal, emptyText) {
    var box = prepCanvas(canvasId);
    if (!box) return;
    var ctx = box.ctx, w = box.w, h = box.h;
    if (!items || items.length === 0) { drawEmpty(ctx, w, h, emptyText); return; }
    var padL = 48, padR = 12, padT = 14, padB = 24;
    var vals = items.map(function (it) { return Number(it.val || 0); });
    vals.push(0);
    if (meanVal != null && isFinite(meanVal)) vals.push(Number(meanVal));
    var minY = Math.min.apply(null, vals);
    var maxY = Math.max.apply(null, vals);
    if (Math.abs(maxY - minY) < 1e-9) { minY = 0; maxY = 1; }
    var spanY = maxY - minY;
    var plotW = w - padL - padR, plotH = h - padT - padB;
    var zeroY = padT + (maxY / spanY) * plotH;

    ctx.strokeStyle = "#243044"; ctx.lineWidth = 1;
    ctx.beginPath(); ctx.moveTo(padL, zeroY); ctx.lineTo(w - padR, zeroY); ctx.stroke();

    var step = plotW / items.length;
    var barW = Math.max(12, Math.min(44, step * 0.62));
    for (var i = 0; i < items.length; i++) {
      var v = Number(items[i].val || 0);
      var bx = padL + i * step + (step - barW) / 2;
      var by = padT + ((maxY - v) / spanY) * plotH;
      var bh = Math.max(2, Math.abs(zeroY - by));
      ctx.fillStyle = items[i].color || (v >= 0 ? "#22c55e" : "#ef4444");
      ctx.fillRect(bx, v >= 0 ? by : zeroY, barW, bh);
      ctx.fillStyle = "#cbd5e1"; ctx.font = "10px ui-monospace, monospace"; ctx.textAlign = "center";
      ctx.fillText(items[i].label, bx + barW / 2, h - 7);
    }
    if (meanVal != null && isFinite(meanVal) && items.length > 0) {
      var my = padT + ((maxY - Number(meanVal)) / spanY) * plotH;
      ctx.save(); ctx.setLineDash([4, 4]); ctx.strokeStyle = "#f59e0b";
      ctx.beginPath(); ctx.moveTo(padL, my); ctx.lineTo(w - padR, my); ctx.stroke();
      ctx.restore();
    }
  }

  function renderTabs(name) {
    activeTab = name;
    $("tabActive").classList.toggle("active", name === "active");
    $("tabOrdering").classList.toggle("active", name === "ordering");
    $("tabHistory").classList.toggle("active", name === "history");
    $("tabEvents").classList.toggle("active", name === "events");
    $("paneActive").classList.toggle("hidden", name !== "active");
    $("paneOrdering").classList.toggle("hidden", name !== "ordering");
    $("paneHistory").classList.toggle("hidden", name !== "history");
    $("paneEvents").classList.toggle("hidden", name !== "events");
  }

  function renderState(s) {
    if (!s || !s.logged_in) {
      $("loginView").classList.remove("hidden");
      $("dashView").classList.add("hidden");
      return;
    }
    $("loginView").classList.add("hidden");
    $("dashView").classList.remove("hidden");

    var cfg = s.config || {};
    var tel = s.telemetry || {};
    var acc = s.account || {};
    var bot = s.bot_ledger || {};
    var ana = s.analytics || {};
    var running = !!tel.running;

    $("dashTitle").textContent = "Plan Z1 · B-206 signal · " + (cfg.symbol || "ETHUSDC");
    $("runBadge").textContent = running ? "RUNNING" : "PAUSED";
    $("runBadge").className = "badge " + (running ? "run" : "stop");
    $("modeBadge").textContent = (s.account_type || "") + " · " + (cfg.time_in_force || "GTX");
    $("btnStart").disabled = running;
    $("btnStop").disabled = !running;
    showErr("dashErr", tel.last_error || "");

    if ($("liveSpeedSel") && cfg.poll_interval_sec != null) {
      var spdStr = String(cfg.poll_interval_sec);
      if (["0.25", "0.5", "1", "2"].indexOf(spdStr) >= 0) $("liveSpeedSel").value = spdStr;
    }
    if ($("liveSizeMode") && $("liveSizeVal") && !sizingDirty) {
      var useMin = !!cfg.auto_min_notional;
      $("liveSizeMode").value = useMin ? "true" : "false";
      $("liveSizeVal").step = useMin ? "0.5" : "0.001";
      $("liveSizeVal").value = useMin ? String(cfg.min_notional_usdc != null ? cfg.min_notional_usdc : 20.5) : String(cfg.base_order_qty != null ? cfg.base_order_qty : 0.012);
    }
    if ($("liveTpMode") && $("liveTpPct") && !sizingDirty) {
      var curTpMode = String(cfg.tp_mode || "net_dyn");
      $("liveTpMode").value = curTpMode;
      $("liveTpPct").value = String(cfg.tp_net_pct != null ? cfg.tp_net_pct : 1.5);
      $("liveTpPct").disabled = curTpMode === "net_dyn";
      $("liveTpPct").style.opacity = curTpMode === "net_dyn" ? "0.45" : "1";
    }
    $("spdPoll").textContent = "Fast Poll: " + fmt(tel.fast_poll_ms, 1) + " ms";
    $("spdLoop").textContent = "Loop Total: " + fmt(tel.last_loop_ms, 1) + " ms";
    $("spdSend").textContent = "Send Limit: " + fmt(tel.last_order_send_ms, 1) + " ms (avg " + fmt(tel.avg_order_send_ms, 1) + " ms)";
    $("spdCancel").textContent = "Cancel Order: " + fmt(tel.last_order_cancel_ms, 1) + " ms (avg " + fmt(tel.avg_order_cancel_ms, 1) + " ms)";

    var tpLabel = (cfg.tp_mode === "fixed" ? "Fixed " : "Dyn ") + fmt(tel.effective_tp_pct, 2) + "%";
    $("marketLine").textContent =
      "Zone: " + fmt(cfg.zone_low, 0) + "-" + fmt(cfg.zone_high, 0) +
      " | Mark: " + fmt(tel.mark_price, 2) +
      " | Bid/Ask: " + fmt(tel.best_bid, 2) + "/" + fmt(tel.best_ask, 2) +
      " | Spacing: " + fmt(tel.spacing_pct, 2) + "%" +
      " | TP: " + tpLabel +
      " | Next Qty: " + fmt(tel.next_order_qty, 3) + " ETH" +
      " | Gate: " + (tel.entry_gate_reason || "-");

    var unit = acc.asset_unit || "USDC";
    $("accEquity").textContent = fmt(acc.equity, 2) + " " + unit;
    $("accWalletLine").textContent = "Wallet: " + fmt(acc.wallet_balance, 2) + " " + unit + " · Mode: " + (tel.position_mode || "-");
    $("accAvail").textContent = fmt(acc.available_balance, 2) + " " + unit;
    $("accPosLine").textContent = "Acct Pos: " + fmt(acc.exchange_pos_qty, 4) + " ETH · uPnL: " + fmt(acc.exchange_unrealized_pnl, 2);

    var openQty = Number(bot.bot_open_qty || 0);
    var capQty = Number(cfg.max_open_qty || 0.20);
    var pct = capQty > 0 ? Math.min(100, (openQty / capQty) * 100) : 0;
    var capU = ana.capital_utilization || {};
    $("botQty").textContent = fmt(openQty, 3) + " / " + fmt(capQty, 2) + " ETH (" + fmt(capU.qty_util_pct, 1) + "%)";
    $("capFill").style.width = pct.toFixed(1) + "%";
    $("botUtilLine").textContent = "Inv Cost: $" + fmt(capU.inventory_cost_usd, 2) + " + Pending: $" + fmt(capU.pending_buy_usd, 2);

    var rcf = Number(bot.bot_realized_cashflow || 0);
    var upnl = Number(bot.bot_unrealized_pnl || 0);
    var totalMtm = rcf + upnl;
    $("botUpnl").textContent = (upnl >= 0 ? "+" : "") + fmt(upnl, 2) + " USDC";
    $("botUpnl").className = "metric-val " + (upnl >= 0 ? "pos" : "neg");
    $("botMtmLine").textContent =
      "Total MTM: " + (totalMtm >= 0 ? "+" : "") + fmt(totalMtm, 2) + " | Hold: " +
      (bot.holding_lots || 0) + " · TP: " + (bot.open_tp_orders || 0);

    var betaInfo = ana.beta || {};
    $("botRealized").textContent = (rcf >= 0 ? "+" : "") + fmt(rcf, 2) + " USDC (" + (bot.closed_trades || 0) + " closed lots)";
    $("botRealized").className = "metric-val " + (rcf >= 0 ? "pos" : "neg");
    $("botBetaLine").textContent = "Beta: " + fmt(betaInfo.realized_beta_vs_eth, 3) + " | Signal: " + (tel.signal_label || "-") + " · " + fmt(tel.spacing_pct, 2) + "%";

    // Render 6 Beta-style analytics charts
    var wList = ana.weekly_realized_cf || [];
    $("subWeekly").textContent = "Mean: $" + fmt(ana.weekly_mean_cf, 2) + "/wk";
    drawBars(
      "chartWeekly",
      wList.map(function (w) { return { label: w.week.slice(5), val: w.net_cf }; }),
      ana.weekly_mean_cf,
      "รอปิดไม้เพื่อสร้าง Weekly CF"
    );

    var accSeries = ana.accumulated_cf_series || [];
    drawLineSeries(
      "chartAccCf",
      [{ color: "#22c55e", points: accSeries.map(function (p, i) { return { x: i, y: Number(p.cum_cf || 0) }; }) }],
      "รอจับคู่ปิดกำไร (+1.5% TP)"
    );

    var eqSeries = ana.equity_vs_eth_series || [];
    drawLineSeries(
      "chartEqEth",
      [
        { color: "#38bdf8", points: eqSeries.map(function (p, i) { return { x: i, y: Number(p.bot_ret_pct || 0) }; }) },
        { color: "#f59e0b", dashed: true, points: eqSeries.map(function (p, i) { return { x: i, y: Number(p.eth_ret_pct || 0) }; }) }
      ],
      "กำลังเก็บ Snapshot Equity vs ETH..."
    );

    drawLineSeries(
      "chartCapUtil",
      [
        { color: "#38bdf8", points: eqSeries.map(function (p, i) { return { x: i, y: Number(p.inventory_cost_usd || 0) }; }) },
        { color: "#a78bfa", dashed: true, points: eqSeries.map(function (p, i) { return { x: i, y: Number(p.inventory_cost_usd || 0) + Number(p.pending_buy_usd || 0) }; }) }
      ],
      "Capital Base: $" + fmt(ana.capital_base_usd, 0)
    );

    var vol = ana.executed_volume || {};
    $("subVol").textContent = "Total: " + fmt(vol.total_volume_eth, 3) + " ETH ($" + fmt(vol.total_turnover_usdc, 2) + ")";
    drawBars(
      "chartVolume",
      [
        { label: "BUY ETH", val: Number(vol.buy_volume_eth || 0), color: "#22c55e" },
        { label: "SELL ETH", val: Number(vol.sell_volume_eth || 0), color: "#38bdf8" }
      ],
      null,
      "ยังไม่มี Match Volume"
    );

    $("kpiRealBeta").textContent = fmt(betaInfo.realized_beta_vs_eth, 3);
    $("kpiSamples").textContent = betaInfo.inception_date
      ? ("Since " + betaInfo.inception_date + " (" + (betaInfo.day_count || 0) + "d · " + (betaInfo.sample_count || 0) + " pts)")
      : ((betaInfo.sample_count || 0) + " snapshots");
    $("kpiInstBeta").textContent = fmt(betaInfo.instant_exposure_beta, 3);
    $("kpiCorr").textContent = "Corr vs ETH: " + fmt(betaInfo.corr_vs_eth, 3);
    $("kpiVolFees").textContent =
      "BUY Turnover: $" + fmt(vol.buy_turnover_usdc, 2) + " | SELL Turnover: $" + fmt(vol.sell_turnover_usdc, 2) +
      " | Fees: $" + fmt(vol.total_fees_usdc, 4) +
      " | Maker Fills: " + (vol.maker_trade_count || 0) + "/" + (vol.matched_trade_count || 0);

    var lots = s.lots || [];
    var earlySet = {};
    (s.early_exit_lots || []).forEach(function (lid) { earlySet[String(lid)] = true; });
    var markPx = Number(tel.mark_price || tel.last_price || 0);

    var activeLots = lots.filter(function (l) { return l.status === "HOLDING" || l.status === "OPEN_TP"; });
    var closedLots = lots.filter(function (l) { return l.status === "CLOSED"; });
    var openOrders = s.owned_open_orders || [];
    $("ledgerBadge").textContent = activeLots.length + " Active · " + openOrders.length + " Ordering · " + closedLots.length + " History";

    // Tab 1: Active Order (open positions held in portfolio)
    var activeHtml = "";
    for (var a = 0; a < activeLots.length; a++) {
      var al = activeLots[a];
      var avgE = Number(al.avg_entry_price || 0);
      var fillQ = Number(al.filled_buy_qty || 0);
      var remQ = Math.max(0, fillQ - Number(al.filled_sell_qty || 0));
      var tp = al.tp_price ? fmt(al.tp_price, 2) : "-";
      var up = (markPx > 0 && avgE > 0) ? (markPx - avgE) * remQ : 0;
      var actCell = earlySet[String(al.lot_id)]
        ? '<td><span class="badge fast">LIMIT EXIT (&gt;ทุน)</span></td>'
        : '<td><button class="btn" style="padding:4px 9px;font-size:11px;" data-early-lot="' + esc(al.lot_id) + '">ปิด Limit (&gt;ทุน)</button></td>';
      activeHtml += "<tr>" +
        "<td>#" + esc(al.lot_id) + "</td>" +
        "<td>" + esc(fmtTs(al.created_utc)) + "</td>" +
        "<td>" + esc(al.model_spec || "B-206") + "</td>" +
        "<td>" + fmt(avgE, 2) + "</td>" +
        "<td>" + fmt(remQ, 3) + "</td>" +
        "<td>" + esc(tp) + "</td>" +
        '<td class="' + (up >= 0 ? "pos" : "neg") + '">' + (up >= 0 ? "+" : "") + fmt(up, 4) + "</td>" +
        "<td>" + esc(al.client_buy_id) + (al.client_sell_id ? (" / " + esc(al.client_sell_id)) : "") + "</td>" +
        actCell +
        "</tr>";
    }
    $("activeBody").innerHTML = activeHtml || '<tr><td colspan="9" style="color:var(--muted);">ยังไม่มีสถานะถือครองอยู่ (Active Order)</td></tr>';

    // Tab 2: Ordering (resting limit orders waiting to match on exchange)
    var ordSorted = openOrders.slice().sort(function (x, y) {
      if (x.side !== y.side) return x.side === "BUY" ? -1 : 1;
      return Number(x.price || 0) - Number(y.price || 0);
    });
    var ordHtml = "";
    for (var o = 0; o < ordSorted.length; o++) {
      var ord = ordSorted[o];
      var side = String(ord.side || "").toUpperCase();
      var opx = Number(ord.price || 0);
      var oq = Number(ord.origQty || 0);
      ordHtml += "<tr>" +
        '<td class="' + (side === "BUY" ? "pos" : "neg") + '"><b>' + esc(side) + "</b></td>" +
        "<td>" + fmt(opx, 2) + "</td>" +
        "<td>" + fmt(oq, 3) + "</td>" +
        "<td>$" + fmt(opx * oq, 2) + "</td>" +
        "<td>" + esc((ord.type || "LIMIT") + " " + (ord.timeInForce || "GTX")) + "</td>" +
        "<td>" + esc(ord.status || "NEW") + "</td>" +
        "<td>" + esc(ord.clientOrderId || ord.orderId) + "</td>" +
        "</tr>";
    }
    $("orderingBody").innerHTML = ordHtml || '<tr><td colspan="7" style="color:var(--muted);">ไม่มีคำสั่งรอ Match บนกระดาน</td></tr>';

    // Tab 3: History (single row per closed trade, timestamps to seconds only, positive Realized CF)
    var histHtml = "";
    for (var h = 0; h < closedLots.length; h++) {
      var cl = closedLots[h];
      var rcfLot = Number(cl.realized_pnl_usd || 0);
      var feesLot = Number(cl.buy_fee_usd || 0) + Number(cl.sell_fee_usd || 0);
      var qLot = Number(cl.filled_sell_qty || cl.filled_buy_qty || 0);
      histHtml += "<tr>" +
        "<td>#" + esc(cl.lot_id) + "</td>" +
        "<td>" + esc(fmtTs(cl.created_utc)) + "</td>" +
        "<td>" + esc(fmtTs(cl.updated_utc)) + "</td>" +
        "<td>" + esc(cl.model_spec || "B-206") + "</td>" +
        "<td>" + fmt(cl.avg_entry_price, 2) + "</td>" +
        "<td>" + fmt(cl.avg_exit_price, 2) + "</td>" +
        "<td>" + fmt(qLot, 3) + "</td>" +
        "<td>" + fmt(feesLot, 5) + "</td>" +
        '<td class="' + (rcfLot >= 0 ? "pos" : "neg") + '"><b>' + (rcfLot >= 0 ? "+" : "") + fmt(rcfLot, 4) + "</b></td>" +
        "<td>" + esc(cl.client_buy_id) + (cl.client_sell_id ? (" / " + esc(cl.client_sell_id)) : "") + "</td>" +
        "</tr>";
    }
    $("historyBody").innerHTML = histHtml || '<tr><td colspan="10" style="color:var(--muted);">ยังไม่มีรายการที่ปิดกำไรแล้ว (History)</td></tr>';

    // Tab 4: Event Log (clean readable formatting with level colors & seconds-only timestamp)
    var evs = s.events || [];
    var evHtml = "";
    for (var j = 0; j < evs.length; j++) {
      var ev = evs[j];
      var lvl = String(ev.level || "INFO").toUpperCase();
      var lvlColor = lvl === "ERROR" ? "#f87171" : (lvl === "WARN" ? "#fbbf24" : "#38bdf8");
      evHtml += '<div class="log-item" style="display:flex;gap:10px;align-items:baseline;padding:6px 4px;line-height:1.45;">' +
        '<span style="color:var(--muted);flex:0 0 auto;">' + esc(fmtTs(ev.ts_utc)) + "</span>" +
        '<span style="color:' + lvlColor + ';font-weight:700;min-width:44px;flex:0 0 auto;">' + esc(lvl) + "</span>" +
        '<span style="color:#e2e8f0;font-weight:700;min-width:145px;flex:0 0 auto;">' + esc(ev.code) + "</span>" +
        '<span style="color:#cbd5e1;white-space:normal;">' + esc(ev.message) + "</span>" +
        "</div>";
    }
    $("eventLog").innerHTML = evHtml || '<div class="sub">ยังไม่มีบันทึกเหตุการณ์</div>';

    // Margin Guardian telemetry & audit table
    var mg = s.margin_guardian || {};
    var mgCfg = mg.config || {};
    var opt = mg.option_balance || {};
    var mgEn = !!mgCfg.enabled, mgDry = mgCfg.dry_run !== false;
    $("mgBadge").textContent = (mgEn ? "ACTIVE" : "DISABLED") + " · " + (mgDry ? "DRY-RUN" : "LIVE");
    $("mgBadge").className = "badge " + (mgEn ? (mgDry ? "stop" : "run") : "stop");
    $("mgRoute").textContent = (s.account_type === "PORTFOLIO_MARGIN") ? "OPTION → SPOT → PM" : "OPTION → UM FUTURES";
    var optStr = (opt.available != null) ? ("$" + fmt(opt.available, 2) + " " + (opt.asset || "USDT")) : (opt.error ? ("ERR: " + opt.error.slice(0, 40)) : "-");
    $("mgStatusLine").textContent =
      "Option Avail: " + optStr +
      " | uniMMR: " + (acc.uni_mmr ? fmt(acc.uni_mmr, 2) : "-") +
      " | Used Today: $" + fmt(mg.used_today_usd || 0, 2) + " / $" + fmt(mgCfg.max_daily_transfer_usd || 500, 0) +
      " | State: " + (mg.last_status || "IDLE");
    if (!guardianDirty) {
      $("mgEnabled").value = mgEn ? "true" : "false";
      $("mgDryRun").value = mgDry ? "true" : "false";
      $("mgAsset").value = mgCfg.asset || "USDT";
      $("mgMinMmr").value = mgCfg.min_unimmr != null ? mgCfg.min_unimmr : 2.5;
      $("mgMinAvail").value = mgCfg.min_available_usd != null ? mgCfg.min_available_usd : 100;
      $("mgAmt").value = mgCfg.transfer_amount_usd != null ? mgCfg.transfer_amount_usd : 100;
      $("mgReserve").value = mgCfg.option_reserve_usd != null ? mgCfg.option_reserve_usd : 50;
      $("mgDailyCap").value = mgCfg.max_daily_transfer_usd != null ? mgCfg.max_daily_transfer_usd : 500;
      $("mgCooldown").value = mgCfg.cooldown_sec != null ? mgCfg.cooldown_sec : 300;
    }
    var mtrs = mg.transfers || [];
    $("mgBody").innerHTML = mtrs.map(function (t) {
      var stCls = (t.status === "OK" || t.status === "SIMULATED") ? "pos" : "neg";
      return "<tr><td>" + esc(fmtTs(t.ts_utc)) + "</td><td><b>" + esc(t.mode) + "</b></td><td>" + esc(t.route) + "</td><td>$" + fmt(t.amount, 2) + " " + esc(t.asset) + "</td><td>" + esc(t.trigger_reason) + "</td><td class='" + stCls + "'>" + esc(t.status) + "</td></tr>";
    }).join("") || '<tr><td colspan="6" style="color:var(--muted);">ยังไม่มีประวัติการโอนจาก Margin Guardian (ต้องเปิดสิทธิ์ Permits Universal Transfer บน API Key)</td></tr>';
  }

  async function refreshState() {
    try { renderState(await api("/api/state")); } catch (e) { showErr("dashErr", e.message); }
  }

  $("loginForm").addEventListener("submit", async function (ev) {
    ev.preventDefault();
    showErr("loginErr", "");
    $("loginBtn").disabled = true;
    try {
      var payload = {
        account_type: $("accountType").value,
        auto_min_notional: $("autoMinNotional").value === "true",
        poll_interval_sec: Number($("pollInterval").value),
        api_key: $("apiKey").value,
        api_secret: $("apiSecret").value,
        symbol: $("symbol").value,
        zone_low: Number($("zoneLow").value),
        zone_high: Number($("zoneHigh").value),
        max_open_qty: Number($("maxOpenQty").value),
        base_order_qty: Number($("baseOrderQty").value),
        min_notional_usdc: Number($("minNotional").value),
        tp_mode: $("tpMode").value,
        tp_net_pct: Number($("tpNetPct").value),
        tp_fee_buffer_pct: Number($("tpBufferPct").value)
      };
      var state = await api("/api/login", {
        method: "POST",
        headers: { "Content-Type": "application/json" },
        body: JSON.stringify(payload)
      });
      $("apiSecret").value = "";
      renderState(state);
    } catch (e) {
      showErr("loginErr", e.message);
    } finally {
      $("loginBtn").disabled = false;
    }
  });

  $("btnStart").addEventListener("click", async function () {
    try { renderState(await api("/api/start", { method: "POST" })); } catch (e) { showErr("dashErr", e.message); }
  });
  $("btnStop").addEventListener("click", async function () {
    try { renderState(await api("/api/stop", { method: "POST" })); } catch (e) { showErr("dashErr", e.message); }
  });
  $("btnCancelOwned").addEventListener("click", async function () {
    if (!window.confirm("ยืนยันถอดเฉพาะออเดอร์ของบอท (ขึ้นต้นด้วย Z1B218)? ออเดอร์อื่นในบัญชีจะไม่ถูกแตะต้อง")) return;
    try { renderState((await api("/api/cancel-owned", { method: "POST" })).state); } catch (e) { showErr("dashErr", e.message); }
  });
  $("btnEarlyExitRecovered").addEventListener("click", async function () {
    try {
      renderState((await api("/api/early-exit-lots", {
        method: "POST",
        headers: { "Content-Type": "application/json" },
        body: JSON.stringify({ min_profit_pct: 0.05 })
      })).state);
    } catch (e) { showErr("dashErr", e.message); }
  });
  $("activeBody").addEventListener("click", async function (ev) {
    var btn = ev.target && ev.target.closest ? ev.target.closest("button[data-early-lot]") : null;
    if (!btn) return;
    var lid = Number(btn.getAttribute("data-early-lot"));
    if (!lid) return;
    try {
      renderState((await api("/api/early-exit-lots", {
        method: "POST",
        headers: { "Content-Type": "application/json" },
        body: JSON.stringify({ lot_ids: [lid], min_profit_pct: 0.05 })
      })).state);
    } catch (e) { showErr("dashErr", e.message); }
  });
  $("btnLogout").addEventListener("click", async function () {
    try { renderState(await api("/api/logout", { method: "POST" })); } catch (e) { showErr("dashErr", e.message); }
  });
  function syncLoginSizingFields() {
    var useMin = $("autoMinNotional").value === "true";
    $("minNotional").disabled = !useMin;
    $("baseOrderQty").disabled = useMin;
    $("minNotional").style.opacity = useMin ? "1" : "0.45";
    $("baseOrderQty").style.opacity = useMin ? "0.45" : "1";
    var dynTp = $("tpMode").value === "net_dyn";
    $("tpNetPct").disabled = dynTp;
    $("tpNetPct").style.opacity = dynTp ? "0.45" : "1";
  }
  $("autoMinNotional").addEventListener("change", syncLoginSizingFields);
  $("tpMode").addEventListener("change", syncLoginSizingFields);
  syncLoginSizingFields();

  $("liveSizeMode").addEventListener("change", function () {
    sizingDirty = true;
    var useMin = $("liveSizeMode").value === "true";
    $("liveSizeVal").step = useMin ? "0.5" : "0.001";
    $("liveSizeVal").value = useMin ? "20.5" : "0.012";
    $("btnSaveSizing").textContent = "บันทึกค่า *";
  });
  $("liveSizeVal").addEventListener("input", function () {
    sizingDirty = true;
    $("btnSaveSizing").textContent = "บันทึกค่า *";
  });
  $("liveTpMode").addEventListener("change", function () {
    sizingDirty = true;
    var dynTp = $("liveTpMode").value === "net_dyn";
    $("liveTpPct").disabled = dynTp;
    $("liveTpPct").style.opacity = dynTp ? "0.45" : "1";
    $("btnSaveSizing").textContent = "บันทึกค่า *";
  });
  $("liveTpPct").addEventListener("input", function () {
    sizingDirty = true;
    $("btnSaveSizing").textContent = "บันทึกค่า *";
  });
  $("btnSaveSizing").addEventListener("click", async function () {
    try {
      var useMin = $("liveSizeMode").value === "true";
      var val = Number($("liveSizeVal").value);
      var tpMode = $("liveTpMode").value;
      var tpPct = Number($("liveTpPct").value);
      var body = useMin
        ? { auto_min_notional: true, min_notional_usdc: val, tp_mode: tpMode, tp_net_pct: tpPct }
        : { auto_min_notional: false, base_order_qty: val, tp_mode: tpMode, tp_net_pct: tpPct };
      var st = await api("/api/sizing", {
        method: "POST",
        headers: { "Content-Type": "application/json" },
        body: JSON.stringify(body)
      });
      sizingDirty = false;
      renderState(st);
      $("btnSaveSizing").textContent = "บันทึกแล้ว ✓";
      window.setTimeout(function () { if (!sizingDirty) $("btnSaveSizing").textContent = "บันทึกค่า"; }, 2200);
    } catch (e) { showErr("dashErr", e.message); }
  });

  $("liveSpeedSel").addEventListener("change", async function () {
    try {
      renderState(await api("/api/speed", {
        method: "POST",
        headers: { "Content-Type": "application/json" },
        body: JSON.stringify({ poll_interval_sec: Number($("liveSpeedSel").value) })
      }));
    } catch (e) { showErr("dashErr", e.message); }
  });

  $("tabActive").addEventListener("click", function () { renderTabs("active"); });
  $("tabOrdering").addEventListener("click", function () { renderTabs("ordering"); });
  $("tabHistory").addEventListener("click", function () { renderTabs("history"); });
  $("tabEvents").addEventListener("click", function () { renderTabs("events"); });

  ["mgEnabled","mgDryRun","mgAsset","mgMinMmr","mgMinAvail","mgAmt","mgReserve","mgDailyCap","mgCooldown"].forEach(function (id) {
    $(id).addEventListener("change", function () { guardianDirty = true; $("btnMgSave").textContent = "บันทึก Guardian *"; });
    $(id).addEventListener("input", function () { guardianDirty = true; $("btnMgSave").textContent = "บันทึก Guardian *"; });
  });
  $("btnMgSave").addEventListener("click", async function () {
    try {
      var body = {
        enabled: $("mgEnabled").value === "true",
        dry_run: $("mgDryRun").value === "true",
        asset: $("mgAsset").value,
        min_unimmr: Number($("mgMinMmr").value),
        min_available_usd: Number($("mgMinAvail").value),
        transfer_amount_usd: Number($("mgAmt").value),
        option_reserve_usd: Number($("mgReserve").value),
        max_daily_transfer_usd: Number($("mgDailyCap").value),
        cooldown_sec: Number($("mgCooldown").value)
      };
      var st = await api("/api/guardian/config", {
        method: "POST",
        headers: { "Content-Type": "application/json" },
        body: JSON.stringify(body)
      });
      guardianDirty = false;
      renderState(st);
      $("btnMgSave").textContent = "บันทึกแล้ว ✓";
      window.setTimeout(function () { if (!guardianDirty) $("btnMgSave").textContent = "บันทึก Guardian"; }, 2200);
    } catch (e) { showErr("dashErr", e.message); }
  });
  $("btnMgNow").addEventListener("click", async function () {
    var amt = Number($("mgAmt").value);
    var dry = $("mgDryRun").value === "true";
    var msg = dry
      ? ("ทดสอบโอนจำลอง (DRY-RUN) จำนวน $" + amt + " จาก Options → Futures?")
      : ("ยืนยันโอนเงินจริง (LIVE) จำนวน $" + amt + " จาก Options → Futures?");
    if (!window.confirm(msg)) return;
    try {
      var res = await api("/api/guardian/transfer-now", {
        method: "POST",
        headers: { "Content-Type": "application/json" },
        body: JSON.stringify({ amount: amt })
      });
      renderState(res.state);
    } catch (e) { showErr("dashErr", e.message); }
  });

  refreshState();
  window.setInterval(refreshState, 1000);
})();
</script>
</body>
</html>"""
    return html.replace("__Z1_CSRF_TOKEN__", csrf_literal, 1)


class _Z1RequestHandler(BaseHTTPRequestHandler):
    controller: Z1WebController
    MAX_BODY_BYTES = 64 * 1024

    def __init__(self, *args: Any, controller: Z1WebController, **kwargs: Any) -> None:
        self.controller = controller
        super().__init__(*args, **kwargs)

    def log_message(self, format: str, *args: Any) -> None:  # noqa: A002 - silent HTTP log avoids leaking context
        return

    def _send_security_headers(self, *, is_html: bool = False) -> None:
        self.send_header("X-Content-Type-Options", "nosniff")
        self.send_header("X-Frame-Options", "DENY")
        self.send_header("Referrer-Policy", "no-referrer")
        if is_html:
            self.send_header(
                "Content-Security-Policy",
                "default-src 'self'; script-src 'unsafe-inline'; style-src 'unsafe-inline'; img-src 'self' data:; connect-src 'self'; frame-ancestors 'none'",
            )

    def _send_json(self, status: int, payload: dict[str, Any], *, close: bool = False) -> None:
        body = json.dumps(payload, ensure_ascii=False).encode("utf-8")
        self.send_response(status)
        self.send_header("Content-Type", "application/json; charset=utf-8")
        self.send_header("Cache-Control", "no-store")
        if close:
            self.send_header("Connection", "close")
            self.close_connection = True
        self._send_security_headers(is_html=False)
        self.send_header("Content-Length", str(len(body)))
        self.end_headers()
        self.wfile.write(body)
        self.wfile.flush()

    def _verify_post_security(self) -> None:
        host = (self.headers.get("Host") or "").strip().lower()
        origin = (self.headers.get("Origin") or "").strip()
        if origin:
            origin_host = urllib.parse.urlparse(origin).netloc.strip().lower()
            if not host or origin_host != host:
                raise _ForbiddenError("Cross-origin POST request rejected")
        else:
            referer = (self.headers.get("Referer") or "").strip()
            if referer:
                ref_host = urllib.parse.urlparse(referer).netloc.strip().lower()
                if not host or ref_host != host:
                    raise _ForbiddenError("Cross-origin Referer rejected")
        provided_csrf = (self.headers.get("X-Z1-CSRF") or "").strip()
        if not provided_csrf or not hmac.compare_digest(provided_csrf, self.controller.csrf_token):
            raise _ForbiddenError("Invalid or missing X-Z1-CSRF token")

    def _read_json_body(self) -> dict[str, Any]:
        raw_len = self.headers.get("Content-Length")
        if raw_len is None or not str(raw_len).strip():
            return {}
        try:
            length = int(str(raw_len).strip())
        except ValueError as exc:
            raise ValueError("Invalid Content-Length header") from exc
        if length < 0:
            raise ValueError("Negative Content-Length header")
        if length == 0:
            return {}
        if length > self.MAX_BODY_BYTES:
            # Drain modest oversize bodies in bounded chunks so clients read the 413 response cleanly without TCP RST.
            remaining = min(length, 256 * 1024)
            while remaining > 0:
                chunk = self.rfile.read(min(remaining, 16384))
                if not chunk:
                    break
                remaining -= len(chunk)
            raise _PayloadTooLargeError(f"Request body exceeds {self.MAX_BODY_BYTES} byte limit")
        raw = self.rfile.read(length).decode("utf-8", errors="replace")
        if not raw.strip():
            return {}
        parsed = json.loads(raw)
        if not isinstance(parsed, dict):
            raise ValueError("JSON body must be an object")
        return parsed

    def do_GET(self) -> None:  # noqa: N802
        path = self.path.split("?", 1)[0]
        if path in {"/", "/index.html"}:
            body = render_dashboard_html(self.controller.csrf_token).encode("utf-8")
            self.send_response(HTTPStatus.OK)
            self.send_header("Content-Type", "text/html; charset=utf-8")
            self.send_header("Cache-Control", "no-store")
            self._send_security_headers(is_html=True)
            self.send_header("Content-Length", str(len(body)))
            self.end_headers()
            self.wfile.write(body)
            return
        if path == "/api/state":
            self._send_json(HTTPStatus.OK, self.controller.get_state())
            return
        self._send_json(HTTPStatus.NOT_FOUND, {"error": "not found"})

    def do_POST(self) -> None:  # noqa: N802
        path = self.path.split("?", 1)[0]
        try:
            self._verify_post_security()
            if path == "/api/login":
                payload = self._read_json_body()
                self._send_json(HTTPStatus.OK, self.controller.login(payload))
                return
            if path == "/api/logout":
                self._send_json(HTTPStatus.OK, self.controller.logout())
                return
            if path == "/api/start":
                self._send_json(HTTPStatus.OK, self.controller.start())
                return
            if path == "/api/stop":
                self._send_json(HTTPStatus.OK, self.controller.stop())
                return
            if path == "/api/speed":
                payload = self._read_json_body()
                self._send_json(HTTPStatus.OK, self.controller.set_speed(payload))
                return
            if path == "/api/sizing":
                payload = self._read_json_body()
                self._send_json(HTTPStatus.OK, self.controller.set_sizing(payload))
                return
            if path == "/api/cancel-owned":
                self._send_json(HTTPStatus.OK, self.controller.cancel_owned())
                return
            if path == "/api/early-exit-lots":
                payload = self._read_json_body()
                self._send_json(HTTPStatus.OK, self.controller.early_exit_lots(payload))
                return
            if path == "/api/refresh":
                self._send_json(HTTPStatus.OK, self.controller.refresh_once())
                return
            if path == "/api/guardian/config":
                payload = self._read_json_body()
                self._send_json(HTTPStatus.OK, self.controller.update_guardian_config(payload))
                return
            if path == "/api/guardian/transfer-now":
                payload = self._read_json_body()
                self._send_json(HTTPStatus.OK, self.controller.trigger_guardian_transfer(payload))
                return
            self._send_json(HTTPStatus.NOT_FOUND, {"error": "not found"})
        except _ForbiddenError as exc:
            self._send_json(HTTPStatus.FORBIDDEN, {"error": str(exc)})
        except _PayloadTooLargeError as exc:
            self._send_json(HTTPStatus.REQUEST_ENTITY_TOO_LARGE, {"error": str(exc)}, close=True)
        except PermissionError as exc:
            self._send_json(HTTPStatus.UNAUTHORIZED, {"error": str(exc)})
        except (ValueError, json.JSONDecodeError, BinanceApiError) as exc:
            self._send_json(HTTPStatus.BAD_REQUEST, {"error": str(exc)})
        except Exception as exc:  # noqa: BLE001
            self.controller.ledger.log_event("API_500", f"{path} failed: {type(exc).__name__}", level="ERROR")
            self._send_json(HTTPStatus.INTERNAL_SERVER_ERROR, {"error": "Internal server error"})


def create_app_server(
    *,
    host: str = "127.0.0.1",
    port: int = 8787,
    data_dir: Path | str = "data/live_z1",
    client_factory: Callable[..., BinanceUmClient] | None = None,
    clock_ms_fn: Callable[[], int] | None = None,
) -> tuple[ThreadingHTTPServer, Z1WebController]:
    """Create local HTTP server + Z1WebController bound to `host:port`."""
    controller = Z1WebController(
        data_dir=Path(data_dir),
        client_factory=client_factory,
        clock_ms_fn=clock_ms_fn,
    )
    handler = partial(_Z1RequestHandler, controller=controller)
    server = ThreadingHTTPServer((host, port), handler)
    server.daemon_threads = True
    return server, controller
