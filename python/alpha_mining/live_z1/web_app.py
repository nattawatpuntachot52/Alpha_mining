"""Local Web Dashboard & RAM-only session controller for Plan Z1 (B-218 ETHUSDC)."""

from __future__ import annotations

from functools import partial
from http import HTTPStatus
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
import json
from pathlib import Path
import threading
import time
from typing import Any, Callable

from .engine import Z1BotConfig, Z1GridEngine
from .exchange_client import BinanceApiError, BinanceUmClient
from .ledger import Z1Ledger


class Z1WebController:
    """Owns the SQLite ledger, optional authenticated engine, and background tick loop.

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
        self._stop_worker = threading.Event()
        self._worker: threading.Thread | None = None

    @property
    def logged_in(self) -> bool:
        with self._lock:
            return self._engine is not None

    def _start_worker(self) -> None:
        self._stop_worker.clear()
        if self._worker is not None and self._worker.is_alive():
            return

        def _loop() -> None:
            while not self._stop_worker.is_set():
                engine: Z1GridEngine | None
                interval = 2.0
                with self._lock:
                    engine = self._engine
                    if engine is not None:
                        interval = max(0.5, float(engine.config.poll_interval_sec))
                if engine is not None:
                    try:
                        if engine.is_running:
                            engine.tick_once()
                        else:
                            engine.refresh_readonly()
                        engine._telemetry.last_error = ""
                    except Exception as exc:  # noqa: BLE001 - keep local loop resilient
                        engine._telemetry.last_error = str(exc)
                        self.ledger.log_event("TICK_ERROR", str(exc), level="ERROR")
                self._stop_worker.wait(timeout=interval)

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
            tp_net_pct=float(payload.get("tp_net_pct") if payload.get("tp_net_pct") is not None else 1.5),
            tp_fee_buffer_pct=float(payload.get("tp_fee_buffer_pct") if payload.get("tp_fee_buffer_pct") is not None else 0.04),
            time_in_force=str(payload.get("time_in_force") or "GTX").strip().upper(),
            poll_interval_sec=float(payload.get("poll_interval_sec") if payload.get("poll_interval_sec") is not None else 2.0),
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
        # Validate connectivity & credentials synchronously before marking logged in.
        engine.warmup()
        engine.refresh_readonly()

        with self._lock:
            self._stop_worker_thread()
            self._client = client
            self._engine = engine
            self._account_type = account_type
            self._last_config = config
            self._session_started_utc = time.strftime("%Y-%m-%dT%H:%M:%SZ", time.gmtime())
            self.ledger.log_event("LOGIN_OK", f"Connected {account_type} for {config.symbol} (RAM-only key)")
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

    def cancel_owned(self) -> dict[str, Any]:
        with self._lock:
            if self._engine is None:
                raise PermissionError("ยังไม่ได้เข้าสู่ระบบค่ะ")
            result = self._engine.cancel_all_owned_orders()
            self._engine.refresh_readonly()
            return {"cancel_result": result, "state": self.get_state()}

    def refresh_once(self) -> dict[str, Any]:
        with self._lock:
            if self._engine is None:
                raise PermissionError("ยังไม่ได้เข้าสู่ระบบค่ะ")
            if self._engine.is_running:
                self._engine.tick_once()
            else:
                self._engine.refresh_readonly()
            return self.get_state()

    def logout(self) -> dict[str, Any]:
        with self._lock:
            self._stop_worker_thread()
            if self._engine is not None and self._engine.is_running:
                self._engine.stop()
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
                    "last_error": "",
                },
                "account": {},
                "bot_ledger": self.ledger.summary(0.0),
                "owned_open_orders": [],
                "lots": self.ledger.list_lots()[:50],
                "events": self.ledger.recent_events(limit=60),
            }


def render_dashboard_html() -> str:
    """Return 100% self-contained single-page HTML dashboard (zero external CDN)."""
    return """<!doctype html>
<html lang="th">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<title>Plan Z1 · B-218 ETHUSDC Robot</title>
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
  .wrap { max-width: 1240px; margin: 0 auto; padding: 20px; }
  .card {
    background: var(--panel);
    border: 1px solid var(--border);
    border-radius: 14px;
    padding: 18px;
    box-shadow: 0 12px 30px rgba(0,0,0,0.28);
  }
  h1, h2, h3 { margin: 0 0 8px 0; font-weight: 700; }
  .sub { color: var(--muted); font-size: 13px; line-height: 1.5; }
  .hidden { display: none !important; }
  .grid-2 { display: grid; grid-template-columns: repeat(2, minmax(0, 1fr)); gap: 16px; }
  .grid-4 { display: grid; grid-template-columns: repeat(4, minmax(0, 1fr)); gap: 14px; }
  @media (max-width: 960px) { .grid-4, .grid-2 { grid-template-columns: 1fr; } }
  .badge {
    display: inline-flex; align-items: center; gap: 6px;
    padding: 4px 10px; border-radius: 999px; font-size: 12px; font-weight: 600;
    background: var(--panel2); border: 1px solid var(--border);
  }
  .badge.run { border-color: rgba(34,197,94,0.45); color: #86efac; background: rgba(34,197,94,0.12); }
  .badge.stop { border-color: rgba(245,158,11,0.45); color: #fcd34d; background: rgba(245,158,11,0.12); }
  .badge.iso { border-color: rgba(56,189,248,0.45); color: #7dd3fc; background: rgba(56,189,248,0.12); }
  .btn {
    border: 1px solid var(--border); background: var(--panel2); color: var(--text);
    padding: 10px 16px; border-radius: 10px; font-weight: 600; font-size: 14px;
    cursor: pointer; transition: 0.15s ease;
  }
  .btn:hover { border-color: var(--accent); }
  .btn:disabled { opacity: 0.5; cursor: not-allowed; }
  .btn-primary { background: linear-gradient(135deg, #0284c7, #2563eb); border-color: #38bdf8; }
  .btn-start { background: linear-gradient(135deg, #16a34a, #15803d); border-color: #22c55e; }
  .btn-stop { background: linear-gradient(135deg, #d97706, #b45309); border-color: #f59e0b; }
  .btn-danger { background: rgba(239,68,68,0.15); border-color: rgba(239,68,68,0.5); color: #fca5a5; }
  .field { margin-bottom: 12px; }
  .field label { display: block; font-size: 12px; color: var(--muted); margin-bottom: 5px; font-weight: 600; }
  .field input, .field select {
    width: 100%; padding: 10px 12px; border-radius: 9px;
    border: 1px solid var(--border); background: #0d131d; color: var(--text);
    font-size: 14px; font-family: var(--mono);
  }
  .metric-label { font-size: 12px; color: var(--muted); }
  .metric-val { font-size: 22px; font-weight: 700; font-family: var(--mono); margin-top: 4px; }
  .metric-sub { font-size: 12px; color: var(--muted); margin-top: 4px; font-family: var(--mono); }
  .pos { color: var(--green); }
  .neg { color: var(--red); }
  .topbar {
    display: flex; flex-wrap: wrap; gap: 12px; justify-content: space-between;
    align-items: center; margin-bottom: 16px;
  }
  .btn-row { display: flex; flex-wrap: wrap; gap: 10px; align-items: center; }
  .alert {
    padding: 10px 14px; border-radius: 10px; font-size: 13px; margin-bottom: 14px;
    border: 1px solid rgba(239,68,68,0.45); background: rgba(239,68,68,0.12); color: #fecaca;
  }
  .progress-track {
    width: 100%; height: 8px; background: #0d131d; border-radius: 999px; overflow: hidden;
    border: 1px solid var(--border); margin-top: 8px;
  }
  .progress-fill { height: 100%; background: linear-gradient(90deg, #38bdf8, #22c55e); width: 0%; transition: width 0.25s; }
  table { width: 100%; border-collapse: collapse; font-size: 13px; }
  th, td { padding: 9px 10px; border-bottom: 1px solid var(--border); text-align: left; font-family: var(--mono); }
  th { color: var(--muted); font-size: 11px; text-transform: uppercase; letter-spacing: 0.04em; }
  .log-list {
    max-height: 230px; overflow-y: auto; font-family: var(--mono); font-size: 12px;
    background: #0c111a; border: 1px solid var(--border); border-radius: 10px; padding: 10px;
  }
  .log-item { padding: 4px 0; border-bottom: 1px dashed rgba(38,50,72,0.55); }
</style>
</head>
<body>
<div class="wrap">
  <div id="loginView" class="card" style="max-width:680px;margin:28px auto;">
    <div style="display:flex;justify-content:space-between;align-items:center;gap:10px;margin-bottom:10px;">
      <div>
        <h2>Plan Z1 · B-218 Live Robot</h2>
        <div class="sub">ETHUSDC Perpetual · โซน 1,000–2,000 · Cap 0.20 ETH · Limit Post-Only (GTX)</div>
      </div>
      <span class="badge iso">MANAGED_ONLY</span>
    </div>
    <p class="sub" style="margin-bottom:16px;">
      ระบบแยกอิสระ 100%: ไม่ยุ่งกับออเดอร์อื่น ไม่เรียก cancelAllOpenOrders และไม่ใช้ Leverage/Margin Ratio ของทั้งพอร์ตมาขวางการยิงไม้
      API Key และ Secret จะเก็บใน RAM เฉพาะตอนเปิดเซสชันเท่านั้น ไม่บันทึกลงไฟล์ค่ะ
    </p>
    <div id="loginErr" class="alert hidden"></div>
    <form id="loginForm">
      <div class="grid-2">
        <div class="field">
          <label>Account Mode</label>
          <select id="accountType">
            <option value="PORTFOLIO_MARGIN">Binance Portfolio Margin (PAPI)</option>
            <option value="STANDARD">Binance Standard USD-M (FAPI)</option>
            <option value="TESTNET">Binance USD-M Testnet</option>
          </select>
        </div>
        <div class="field">
          <label>ขนาดไม้ต่อคำสั่ง (ETHUSDC Min Notional = 20 USDC)</label>
          <select id="autoMinNotional">
            <option value="true">Auto Min 20.5 USDC (แนะนำ — ยิงได้จริงทุกโซน)</option>
            <option value="false">Fixed Base Qty (0.012 ETH)</option>
          </select>
        </div>
      </div>
      <div class="field">
        <label>Binance API Key</label>
        <input id="apiKey" type="text" autocomplete="off" placeholder="กรอก Binance API Key">
      </div>
      <div class="field">
        <label>Binance API Secret</label>
        <input id="apiSecret" type="password" autocomplete="off" placeholder="กรอก Binance API Secret">
      </div>
      <div class="grid-4">
        <div class="field"><label>Symbol</label><input id="symbol" value="ETHUSDC"></div>
        <div class="field"><label>Zone Low</label><input id="zoneLow" type="number" step="1" value="1000"></div>
        <div class="field"><label>Zone High</label><input id="zoneHigh" type="number" step="1" value="2000"></div>
        <div class="field"><label>Max Bot Cap (ETH)</label><input id="maxOpenQty" type="number" step="0.01" value="0.20"></div>
      </div>
      <div class="grid-4">
        <div class="field"><label>Base Lot (ETH)</label><input id="baseOrderQty" type="number" step="0.001" value="0.012"></div>
        <div class="field"><label>Min Notional (USDC)</label><input id="minNotional" type="number" step="0.5" value="20.5"></div>
        <div class="field"><label>TP Net Target (%)</label><input id="tpNetPct" type="number" step="0.1" value="1.5"></div>
        <div class="field"><label>Maker Buffer (%)</label><input id="tpBufferPct" type="number" step="0.01" value="0.04"></div>
      </div>
      <div style="display:flex;justify-content:flex-end;margin-top:8px;">
        <button id="loginBtn" type="submit" class="btn btn-primary">เชื่อมต่อ API และเข้าสู่ Dashboard</button>
      </div>
    </form>
  </div>

  <div id="dashView" class="hidden">
    <div class="card topbar">
      <div>
        <div style="display:flex;align-items:center;gap:10px;flex-wrap:wrap;">
          <h2 id="dashTitle" style="margin:0;">Plan Z1 · B-218 · ETHUSDC</h2>
          <span id="runBadge" class="badge stop">PAUSED</span>
          <span id="modeBadge" class="badge iso">PORTFOLIO_MARGIN</span>
          <span class="badge">Prefix: Z1B218</span>
        </div>
        <div id="marketLine" class="sub" style="margin-top:6px;">Mark: - | Bid / Ask: - | Signal: -</div>
      </div>
      <div class="btn-row">
        <button id="btnStart" class="btn btn-start" type="button">เริ่มรันบอท (Start)</button>
        <button id="btnStop" class="btn btn-stop" type="button">หยุดรันบอท (Stop)</button>
        <button id="btnCancelOwned" class="btn btn-danger" type="button">ยกเลิกเฉพาะออเดอร์บอท</button>
        <button id="btnLogout" class="btn" type="button">ออกจากระบบ</button>
      </div>
    </div>

    <div id="dashErr" class="alert hidden"></div>

    <h3 style="font-size:14px;color:var(--muted);margin:6px 0 10px 2px;">1) ภาพรวมบัญชี Exchange (แสดงผลอ้างอิง — ไม่ใช้บล็อกการวางไม้)</h3>
    <div class="grid-4" style="margin-bottom:16px;">
      <div class="card"><div class="metric-label">Account Equity</div><div id="accEquity" class="metric-val">-</div><div id="accUniMmr" class="metric-sub">-</div></div>
      <div class="card"><div class="metric-label">Wallet Balance (USDC)</div><div id="accWallet" class="metric-val">-</div><div id="accMode" class="metric-sub">Position Mode: -</div></div>
      <div class="card"><div class="metric-label">Available Balance</div><div id="accAvail" class="metric-val">-</div><div id="accMark" class="metric-sub">Mark Price: -</div></div>
      <div class="card"><div class="metric-label">Whole Account ETH Pos</div><div id="accPos" class="metric-val">-</div><div id="accUpnl" class="metric-sub">Exchange uPnL: -</div></div>
    </div>

    <h3 style="font-size:14px;color:var(--muted);margin:6px 0 10px 2px;">2) ระบบเฉพาะของ Plan Z1 (Isolated Bot Ledger & B-218 Telemetry)</h3>
    <div class="grid-4" style="margin-bottom:16px;">
      <div class="card">
        <div class="metric-label">Bot Open Exposure / Cap</div>
        <div id="botQty" class="metric-val">0.000 / 0.200</div>
        <div class="progress-track"><div id="capFill" class="progress-fill"></div></div>
        <div id="botPending" class="metric-sub">Pending Buy: 0.000 ETH</div>
      </div>
      <div class="card"><div class="metric-label">Bot Unrealized PnL</div><div id="botUpnl" class="metric-val">0.00</div><div id="botOpenCounts" class="metric-sub">Holding Lots: 0 | Open Orders: 0</div></div>
      <div class="card"><div class="metric-label">Bot Realized Cashflow</div><div id="botRealized" class="metric-val">0.00</div><div id="botClosed" class="metric-sub">Closed Trades: 0</div></div>
      <div class="card"><div class="metric-label">B-218 Signal & Spacing</div><div id="bSignal" class="metric-val">-</div><div id="bGate" class="metric-sub">Gate: -</div></div>
    </div>

    <div class="grid-2">
      <div class="card">
        <h3 style="margin-bottom:10px;">รายการไม้ของบอท (Z1 Lots & Limit GTX TP)</h3>
        <div style="overflow-x:auto;">
          <table>
            <thead>
              <tr><th>Lot</th><th>Status</th><th>Entry</th><th>Qty</th><th>TP (GTX)</th><th>PnL</th><th>Buy / Sell ID</th></tr>
            </thead>
            <tbody id="lotsBody"></tbody>
          </table>
        </div>
      </div>
      <div class="card">
        <h3 style="margin-bottom:10px;">บันทึกเหตุการณ์ล่าสุด (Live Event Log)</h3>
        <div id="eventLog" class="log-list"></div>
      </div>
    </div>
  </div>
</div>

<script>
(function () {
  var pollTimer = null;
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
  function showErr(elId, msg) {
    var el = $(elId);
    if (!msg) { el.classList.add("hidden"); el.textContent = ""; return; }
    el.textContent = msg;
    el.classList.remove("hidden");
  }
  async function api(url, opts) {
    var res = await fetch(url, opts || {});
    var data = {};
    try { data = await res.json(); } catch (e) {}
    if (!res.ok) {
      throw new Error(data.error || ("HTTP " + res.status));
    }
    return data;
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
    var running = !!tel.running;

    $("dashTitle").textContent = "Plan Z1 · B-218 · " + (cfg.symbol || "ETHUSDC");
    $("runBadge").textContent = running ? "RUNNING" : "PAUSED";
    $("runBadge").className = "badge " + (running ? "run" : "stop");
    $("modeBadge").textContent = (s.account_type || "") + " · " + (cfg.time_in_force || "GTX");
    $("btnStart").disabled = running;
    $("btnStop").disabled = !running;
    showErr("dashErr", tel.last_error || "");

    $("marketLine").textContent =
      "Zone: " + fmt(cfg.zone_low, 0) + " - " + fmt(cfg.zone_high, 0) +
      " | Mark: " + fmt(tel.mark_price, 2) +
      " | Bid/Ask: " + fmt(tel.best_bid, 2) + " / " + fmt(tel.best_ask, 2) +
      " | Next Qty: " + fmt(tel.next_order_qty, 3) + " ETH" +
      " | Updated: " + (tel.last_tick_utc || "-");

    var unit = acc.asset_unit || "USDC";
    $("accEquity").textContent = fmt(acc.equity, 2) + " " + unit;
    $("accUniMmr").textContent = acc.uni_mmr != null ? ("uniMMR: " + fmt(acc.uni_mmr, 2)) : ("Status: " + (acc.status || "OK"));
    $("accWallet").textContent = fmt(acc.wallet_balance, 2) + " " + unit;
    $("accMode").textContent = "Position Mode: " + (tel.position_mode || "-");
    $("accAvail").textContent = fmt(acc.available_balance, 2) + " " + unit;
    $("accMark").textContent = "Mark: " + fmt(tel.mark_price, 2);
    $("accPos").textContent = fmt(acc.exchange_pos_qty, 4) + " ETH";
    $("accUpnl").textContent = "Exchange uPnL: " + fmt(acc.exchange_unrealized_pnl, 2) + " " + unit;

    var openQty = Number(bot.bot_open_qty || 0);
    var capQty = Number(cfg.max_open_qty || 0.20);
    var pct = capQty > 0 ? Math.min(100, (openQty / capQty) * 100) : 0;
    $("botQty").textContent = fmt(openQty, 3) + " / " + fmt(capQty, 2) + " ETH";
    $("capFill").style.width = pct.toFixed(1) + "%";
    $("botPending").textContent = "Committed (incl open buy): " + fmt(bot.bot_committed_qty, 3) + " ETH";

    var upnl = Number(bot.bot_unrealized_pnl || 0);
    $("botUpnl").textContent = (upnl >= 0 ? "+" : "") + fmt(upnl, 2) + " USDC";
    $("botUpnl").className = "metric-val " + (upnl >= 0 ? "pos" : "neg");
    $("botOpenCounts").textContent =
      "Holding: " + (bot.holding_lots || 0) +
      " | Open Buy: " + (bot.open_buy_orders || 0) +
      " | Open TP: " + (bot.open_tp_orders || 0);

    var rcf = Number(bot.bot_realized_cashflow || 0);
    $("botRealized").textContent = (rcf >= 0 ? "+" : "") + fmt(rcf, 2) + " USDC";
    $("botRealized").className = "metric-val " + (rcf >= 0 ? "pos" : "neg");
    $("botClosed").textContent = "Closed Trades: " + (bot.closed_trades || 0);

    $("bSignal").textContent = (tel.signal_label || "-") + " · " + fmt(tel.spacing_pct, 2) + "%";
    $("bGate").textContent = "Gate: " + (tel.entry_gate_reason || "-") + (tel.deferred_tp_count ? (" · Deferred TP: " + tel.deferred_tp_count) : "");

    var lots = s.lots || [];
    var rowsHtml = "";
    for (var i = 0; i < lots.length; i++) {
      var l = lots[i];
      var entry = Number(l.avg_entry_price || 0) > 0 ? fmt(l.avg_entry_price, 2) : fmt(l.target_buy_price, 2);
      var qty = Number(l.filled_buy_qty || 0) > 0 ? fmt(l.filled_buy_qty, 3) : fmt(l.target_qty, 3);
      var tp = l.tp_price ? fmt(l.tp_price, 2) : "-";
      var pnl = l.status === "CLOSED" ? fmt(l.realized_pnl_usd, 2) : "-";
      rowsHtml += "<tr>" +
        "<td>#" + esc(l.lot_id) + "</td>" +
        "<td>" + esc(l.status) + "</td>" +
        "<td>" + esc(entry) + "</td>" +
        "<td>" + esc(qty) + "</td>" +
        "<td>" + esc(tp) + "</td>" +
        "<td>" + esc(pnl) + "</td>" +
        "<td>" + esc(l.client_buy_id) + (l.client_sell_id ? (" / " + esc(l.client_sell_id)) : "") + "</td>" +
        "</tr>";
    }
    $("lotsBody").innerHTML = rowsHtml || '<tr><td colspan="7" style="color:var(--muted);">ยังไม่มีรายการไม้ของ Z1</td></tr>';

    var evs = s.events || [];
    var evHtml = "";
    for (var j = 0; j < evs.length; j++) {
      var ev = evs[j];
      evHtml += '<div class="log-item"><span style="color:var(--muted);">[' + esc(ev.ts_utc) + ']</span> <b>' + esc(ev.code) + '</b>: ' + esc(ev.message) + '</div>';
    }
    $("eventLog").innerHTML = evHtml || '<div class="sub">ยังไม่มีบันทึกเหตุการณ์</div>';
  }

  async function refreshState() {
    try {
      var state = await api("/api/state");
      renderState(state);
    } catch (e) {
      showErr("dashErr", e.message);
    }
  }

  $("loginForm").addEventListener("submit", async function (ev) {
    ev.preventDefault();
    showErr("loginErr", "");
    $("loginBtn").disabled = true;
    try {
      var payload = {
        account_type: $("accountType").value,
        auto_min_notional: $("autoMinNotional").value === "true",
        api_key: $("apiKey").value,
        api_secret: $("apiSecret").value,
        symbol: $("symbol").value,
        zone_low: Number($("zoneLow").value),
        zone_high: Number($("zoneHigh").value),
        max_open_qty: Number($("maxOpenQty").value),
        base_order_qty: Number($("baseOrderQty").value),
        min_notional_usdc: Number($("minNotional").value),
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
    if (!window.confirm("ยืนยันยกเลิกเฉพาะออเดอร์ของบอท (ขึ้นต้นด้วย Z1B218)? ออเดอร์อื่นในบัญชีจะไม่ถูกแตะต้อง")) return;
    try {
      var res = await api("/api/cancel-owned", { method: "POST" });
      renderState(res.state);
    } catch (e) { showErr("dashErr", e.message); }
  });
  $("btnLogout").addEventListener("click", async function () {
    try { renderState(await api("/api/logout", { method: "POST" })); } catch (e) { showErr("dashErr", e.message); }
  });

  refreshState();
  pollTimer = window.setInterval(refreshState, 2000);
})();
</script>
</body>
</html>"""


class _Z1RequestHandler(BaseHTTPRequestHandler):
    controller: Z1WebController

    def __init__(self, *args: Any, controller: Z1WebController, **kwargs: Any) -> None:
        self.controller = controller
        super().__init__(*args, **kwargs)

    def log_message(self, format: str, *args: Any) -> None:  # noqa: A002 - silent HTTP log avoids leaking context
        return

    def _send_json(self, status: int, payload: dict[str, Any]) -> None:
        body = json.dumps(payload, ensure_ascii=False).encode("utf-8")
        self.send_response(status)
        self.send_header("Content-Type", "application/json; charset=utf-8")
        self.send_header("Cache-Control", "no-store")
        self.send_header("Content-Length", str(len(body)))
        self.end_headers()
        self.wfile.write(body)

    def _read_json_body(self) -> dict[str, Any]:
        length = int(self.headers.get("Content-Length") or 0)
        if length <= 0:
            return {}
        raw = self.rfile.read(min(length, 1024 * 64)).decode("utf-8", errors="replace")
        if not raw.strip():
            return {}
        parsed = json.loads(raw)
        if not isinstance(parsed, dict):
            raise ValueError("JSON body must be an object")
        return parsed

    def do_GET(self) -> None:  # noqa: N802
        path = self.path.split("?", 1)[0]
        if path in {"/", "/index.html"}:
            body = render_dashboard_html().encode("utf-8")
            self.send_response(HTTPStatus.OK)
            self.send_header("Content-Type", "text/html; charset=utf-8")
            self.send_header("Cache-Control", "no-store")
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
            if path == "/api/login":
                payload = self._read_json_body()
                state = self.controller.login(payload)
                self._send_json(HTTPStatus.OK, state)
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
            if path == "/api/cancel-owned":
                self._send_json(HTTPStatus.OK, self.controller.cancel_owned())
                return
            if path == "/api/refresh":
                self._send_json(HTTPStatus.OK, self.controller.refresh_once())
                return
            self._send_json(HTTPStatus.NOT_FOUND, {"error": "not found"})
        except PermissionError as exc:
            self._send_json(HTTPStatus.UNAUTHORIZED, {"error": str(exc)})
        except (ValueError, BinanceApiError) as exc:
            self._send_json(HTTPStatus.BAD_REQUEST, {"error": str(exc)})
        except Exception as exc:  # noqa: BLE001
            self._send_json(HTTPStatus.INTERNAL_SERVER_ERROR, {"error": str(exc)})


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
