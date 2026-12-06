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

from .dashboard_ui import render_dashboard_html
from .engine import Z1BotConfig, Z1GridEngine
from .exchange_client import BinanceApiError, BinanceUmClient
from .ledger import Z1Ledger

__all__ = ["Z1WebController", "create_app_server", "render_dashboard_html"]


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

        raw_init_cap = payload.get("initial_capital_usdc")
        if raw_init_cap is not None and str(raw_init_cap).strip() != "":
            req_cap = float(raw_init_cap)
            if abs(req_cap - self.ledger.get_capital_base_usdc()) >= 0.01:
                self.ledger.adjust_capital(
                    req_cap,
                    mode="set",
                    note="login_config",
                    ts_ms=self._clock_ms_fn() if self._clock_ms_fn is not None else None,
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
            raw_cap = payload.get("max_open_qty")
            self._engine.set_sizing(
                auto_min_notional=use_min,
                base_order_qty=None if raw_base is None else float(raw_base),
                min_notional_usdc=None if raw_not is None else float(raw_not),
                tp_mode=None if raw_tp_mode is None else str(raw_tp_mode),
                tp_net_pct=None if raw_tp_net is None else float(raw_tp_net),
                max_open_qty=None if raw_cap is None else float(raw_cap),
            )
            self._last_config = self._engine.config
            return self.get_state()

    def update_capital(self, payload: dict[str, Any]) -> dict[str, Any]:
        """Add to or set bot capital base (`initial_capital_usdc`) and/or update live `max_open_qty`."""
        with self._lock:
            if self._engine is None:
                raise PermissionError("ยังไม่ได้เข้าสู่ระบบค่ะ")
            raw_amt = payload.get("amount_usdc")
            raw_cap = payload.get("max_open_qty")
            if raw_amt is None and raw_cap is None:
                raise ValueError("กรุณาระบุ amount_usdc หรือ max_open_qty ค่ะ")

            result: dict[str, Any] = {}
            if raw_amt is not None:
                mode = str(payload.get("mode") or "add").strip().lower()
                note = str(payload.get("note") or "").strip()
                ts_ms = self._clock_ms_fn() if self._clock_ms_fn is not None else None
                result = self.ledger.adjust_capital(float(raw_amt), mode=mode, note=note, ts_ms=ts_ms)
            if raw_cap is not None:
                new_cap = self._engine.set_max_open_qty(float(raw_cap))
                self._last_config = self._engine.config
                result["max_open_qty"] = new_cap

            ref_px = float(self._engine._telemetry.mark_price or self._engine._telemetry.last_price or 0.0)
            if ref_px > 0.0:
                self.ledger.record_equity_snapshot(
                    ts_ms=self._engine._clock_ms(),
                    eth_price=ref_px,
                    max_open_qty=self._engine.config.max_open_qty,
                    zone_low=self._engine.config.zone_low,
                    zone_high=self._engine.config.zone_high,
                    force=True,
                )
            return {"capital_result": result, "state": self.get_state()}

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
                "lots": self.ledger.list_snapshot_lots(closed_limit=250),
                "matched_trades": self.ledger.list_matched_trades(limit=120),
                "fifo_accounting": self.ledger.accounting(),
                "events": self.ledger.recent_events(limit=60),
            }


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
            if path == "/api/capital":
                payload = self._read_json_body()
                self._send_json(HTTPStatus.OK, self.controller.update_capital(payload))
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
