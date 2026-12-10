"""Offline tests for Plan Z1 (B-218 ETHUSDC live bot & local web dashboard)."""

from __future__ import annotations

from decimal import Decimal
import hashlib
import hmac
import json
import math
from pathlib import Path
import re
import shutil
import sqlite3
import subprocess
import sys
import tempfile
import threading
import unittest
import urllib.error
import urllib.parse
import urllib.request

_PYTHON_SRC = Path(__file__).resolve().parents[1]
if str(_PYTHON_SRC) not in sys.path:
    sys.path.insert(0, str(_PYTHON_SRC))

from alpha_mining.live_z1.engine import Z1BotConfig, Z1GridEngine
from alpha_mining.live_z1.exchange_client import (
    BinanceApiError,
    BinanceUmClient,
    SymbolFilters,
    _default_transport,
    _drop_pooled_conn,
    compute_safe_order_qty,
)
from alpha_mining.live_z1.ledger import Z1Ledger
from alpha_mining.live_z1.web_app import Z1WebController, create_app_server, render_dashboard_html


def _build_spring_armed_klines(count: int = 850, base_price: float = 1600.0) -> list[list[str | int]]:
    """Build 1m klines ending in an upward/damped spring inflection so 15m Hooke Spring (+1) arms."""
    rows: list[list[str | int]] = []
    start_ms = 1_700_000_000_000
    for i in range(count):
        # Smooth multi-15m oscillation finishing in a dip-then-bounce to trigger spring_hooke_45_-0.5_0.6 == +1
        phase = i / 15.0
        if i < count - 60:
            px = base_price + 18.0 * math.sin(phase / 4.0)
        elif i < count - 30:
            px = base_price - 22.0 * ((i - (count - 60)) / 30.0)
        else:
            px = (base_price - 22.0) + 12.0 * ((i - (count - 30)) / 30.0)
        o_ms = start_ms + i * 60_000
        c_ms = o_ms + 59_999
        rows.append([o_ms, f"{px - 0.5:.2f}", f"{px + 1.0:.2f}", f"{px - 1.0:.2f}", f"{px:.2f}", "120.0", c_ms])
    return rows


class MockBinanceExchange:
    """In-memory mock Binance UM / Portfolio Margin HTTP transport for deterministic testing."""

    def __init__(
        self,
        *,
        account_type: str = "PORTFOLIO_MARGIN",
        dual_side: bool = False,
        bid: float = 1590.0,
        ask: float = 1591.0,
        mark: float = 1590.5,
        foreign_pos_qty: float = 1.50,
    ) -> None:
        self.account_type = account_type
        self.dual_side = dual_side
        self.bid = bid
        self.ask = ask
        self.mark = mark
        self.foreign_pos_qty = foreign_pos_qty
        self.expected_secret = "test_secret_key"
        self.klines = _build_spring_armed_klines(850, base_price=1600.0)
        self.orders: dict[str, dict[str, str | float | int]] = {
            "MANUAL_ORDER_XYZ": {
                "symbol": "ETHUSDC",
                "orderId": 999001,
                "clientOrderId": "MANUAL_ORDER_XYZ",
                "side": "BUY",
                "positionSide": "LONG" if dual_side else "BOTH",
                "type": "LIMIT",
                "timeInForce": "GTC",
                "price": "1500.00",
                "origQty": "0.05",
                "executedQty": "0",
                "avgPrice": "0",
                "cumQuote": "0",
                "status": "NEW",
            }
        }
        self.user_trades: list[dict[str, str | int]] = []
        self.next_order_id = 1000
        self.next_trade_id = 5000
        self.calls: list[tuple[str, str]] = []
        self.fail_next_gtx = False
        self.fail_next_signed_1021 = False
        self.timeout_after_accept_next_post = False
        self.fill_on_next_cancel_cid: str | None = None
        self.hide_orig_cid_lookup: set[str] = set()
        self.hide_order_id_lookup: set[str] = set()
        self.bulk_cancel_called = False

    def partial_fill_and_cancel_order(
        self,
        client_order_id: str,
        *,
        partial_qty: float,
        fill_price: float | None = None,
        fee_usdc: float = 0.002,
    ) -> None:
        o = self.orders[client_order_id]
        px = float(fill_price if fill_price is not None else o["price"])
        o["executedQty"] = f"{partial_qty:.4f}"
        o["avgPrice"] = f"{px:.2f}"
        o["cumQuote"] = f"{partial_qty * px:.4f}"
        o["status"] = "CANCELED"
        self.next_trade_id += 1
        self.user_trades.append(
            {
                "id": self.next_trade_id,
                "orderId": o["orderId"],
                "symbol": "ETHUSDC",
                "side": o["side"],
                "price": f"{px:.2f}",
                "qty": f"{partial_qty:.4f}",
                "commission": f"{fee_usdc:.6f}",
                "commissionAsset": "USDC",
                "realizedPnl": "0.15" if o["side"] == "SELL" else "0",
            }
        )

    def fill_order(self, client_order_id: str, fill_price: float | None = None, fee_usdc: float = 0.005) -> None:
        o = self.orders[client_order_id]
        px = float(fill_price if fill_price is not None else o["price"])
        qty = float(o["origQty"])
        o["executedQty"] = f"{qty:.4f}"
        o["avgPrice"] = f"{px:.2f}"
        o["cumQuote"] = f"{qty * px:.4f}"
        o["status"] = "FILLED"
        self.next_trade_id += 1
        self.user_trades.append(
            {
                "id": self.next_trade_id,
                "orderId": o["orderId"],
                "symbol": "ETHUSDC",
                "side": o["side"],
                "price": f"{px:.2f}",
                "qty": f"{qty:.4f}",
                "commission": f"{fee_usdc:.6f}",
                "commissionAsset": "USDC",
                "realizedPnl": "0.35" if o["side"] == "SELL" else "0",
            }
        )

    def transport(self, method: str, url: str, headers: dict[str, str], timeout: float) -> tuple[int, str]:
        parsed = urllib.parse.urlparse(url)
        path = parsed.path
        self.calls.append((method, path))
        q = urllib.parse.parse_qs(parsed.query, keep_blank_values=True)
        flat = {k: v[-1] for k, v in q.items()}

        if "allOpenOrders" in path:
            self.bulk_cancel_called = True
            return 500, json.dumps({"code": -9999, "msg": "bulk cancel forbidden"})

        # Public market endpoints
        if path == "/fapi/v1/time":
            return 200, json.dumps({"serverTime": 1_800_000_000_000})
        if path == "/fapi/v1/exchangeInfo":
            return 200, json.dumps(
                {
                    "symbols": [
                        {
                            "symbol": "ETHUSDC",
                            "quoteAsset": "USDC",
                            "filters": [
                                {"filterType": "PRICE_FILTER", "tickSize": "0.01"},
                                {"filterType": "LOT_SIZE", "stepSize": "0.001", "minQty": "0.001"},
                                {"filterType": "MIN_NOTIONAL", "notional": "20"},
                                {"filterType": "PERCENT_PRICE", "multiplierUp": "1.0500", "multiplierDown": "0.9500"},
                            ],
                        }
                    ]
                }
            )
        if path == "/fapi/v1/ticker/bookTicker":
            return 200, json.dumps({"symbol": "ETHUSDC", "bidPrice": f"{self.bid:.2f}", "askPrice": f"{self.ask:.2f}"})
        if path == "/fapi/v1/premiumIndex":
            return 200, json.dumps({"symbol": "ETHUSDC", "markPrice": f"{self.mark:.2f}"})
        if path == "/fapi/v1/klines":
            lim = int(flat.get("limit", "250"))
            return 200, json.dumps(self.klines[-lim:])

        # Signed private endpoints: verify HMAC-SHA256 & API key header
        if not headers.get("X-MBX-APIKEY"):
            return 401, json.dumps({"code": -2015, "msg": "Invalid API-key"})
        if self.fail_next_signed_1021:
            self.fail_next_signed_1021 = False
            return 400, json.dumps({"code": -1021, "msg": "Timestamp for this request is outside of the recvWindow."})
        raw_params = [(k, v) for k, v in urllib.parse.parse_qsl(parsed.query, keep_blank_values=True) if k != "signature"]
        unsigned_query = urllib.parse.urlencode(raw_params)
        expected_sig = hmac.new(self.expected_secret.encode("utf-8"), unsigned_query.encode("utf-8"), hashlib.sha256).hexdigest()
        if flat.get("signature") != expected_sig:
            return 401, json.dumps({"code": -1022, "msg": "Signature invalid"})

        if path in {"/papi/v1/um/accountConfig", "/fapi/v1/positionSide/dual"}:
            return 200, json.dumps({"dualSidePosition": self.dual_side})

        if path == "/papi/v1/account":
            return 200, json.dumps(
                {"accountEquity": "5200.50", "totalAvailableBalance": "4100.25", "uniMMR": "12.40", "accountStatus": "NORMAL"}
            )
        if path == "/papi/v1/balance":
            return 200, json.dumps([{"asset": "USDC", "crossWalletBalance": "5000.00", "umWalletBalance": "5000.00"}])
        if path == "/fapi/v2/account":
            return 200, json.dumps(
                {
                    "canTrade": True,
                    "assets": [{"asset": "USDC", "marginBalance": "3100.00", "walletBalance": "3050.00", "availableBalance": "2800.00"}],
                }
            )
        if path in {"/papi/v1/um/positionRisk", "/fapi/v3/positionRisk"}:
            return 200, json.dumps(
                [
                    {
                        "symbol": "ETHUSDC",
                        "positionAmt": f"{self.foreign_pos_qty}",
                        "unRealizedProfit": "125.40",
                        "markPrice": f"{self.mark:.2f}",
                    }
                ]
            )
        if path in {"/papi/v1/um/openOrders", "/fapi/v1/openOrders"}:
            return 200, json.dumps([o for o in self.orders.values() if o["status"] == "NEW"])
        if path in {"/papi/v1/um/userTrades", "/fapi/v1/userTrades"}:
            return 200, json.dumps(self.user_trades)

        if path in {"/papi/v1/um/order", "/fapi/v1/order"}:
            if method == "GET":
                cid = flat.get("origClientOrderId", "")
                oid = flat.get("orderId", "")
                if cid:
                    if cid in self.hide_orig_cid_lookup or cid not in self.orders:
                        return 400, json.dumps({"code": -2013, "msg": "Order does not exist."})
                    return 200, json.dumps(self.orders[cid])
                if oid:
                    if oid in self.hide_order_id_lookup:
                        return 400, json.dumps({"code": -2013, "msg": "Order does not exist."})
                    match = next((o for o in self.orders.values() if str(o["orderId"]) == str(oid)), None)
                    if match is None:
                        return 400, json.dumps({"code": -2013, "msg": "Order does not exist."})
                    return 200, json.dumps(match)
                return 400, json.dumps({"code": -2013, "msg": "Order does not exist."})
            if method == "DELETE":
                cid = flat.get("origClientOrderId", "")
                if self.fill_on_next_cancel_cid and cid == self.fill_on_next_cancel_cid:
                    self.fill_on_next_cancel_cid = None
                    self.fill_order(cid, fee_usdc=0.004)
                    return 400, json.dumps({"code": -2011, "msg": "Unknown order sent."})
                if cid not in self.orders or self.orders[cid]["status"] != "NEW":
                    return 400, json.dumps({"code": -2011, "msg": "Unknown order sent."})
                self.orders[cid]["status"] = "CANCELED"
                return 200, json.dumps(self.orders[cid])
            if method == "POST":
                if self.fail_next_gtx:
                    self.fail_next_gtx = False
                    return 400, json.dumps({"code": -5022, "msg": "Post Only order will be rejected."})
                self.next_order_id += 1
                cid = flat["newClientOrderId"]
                if re.fullmatch(r"[A-Za-z0-9_-]{1,36}", cid) is None:
                    return 400, json.dumps({"code": -4015, "msg": "Client order id is not valid."})
                order = {
                    "symbol": "ETHUSDC",
                    "orderId": self.next_order_id,
                    "clientOrderId": cid,
                    "side": flat["side"],
                    "positionSide": flat["positionSide"],
                    "reduceOnly": flat.get("reduceOnly", ""),
                    "type": flat["type"],
                    "timeInForce": flat["timeInForce"],
                    "price": flat["price"],
                    "origQty": flat["quantity"],
                    "executedQty": "0",
                    "avgPrice": "0",
                    "cumQuote": "0",
                    "status": "NEW",
                }
                self.orders[cid] = order
                if self.timeout_after_accept_next_post:
                    self.timeout_after_accept_next_post = False
                    raise OSError("simulated read timeout after Binance accepted order")
                return 200, json.dumps(order)

        return 404, json.dumps({"code": -404, "msg": f"unhandled {method} {path}"})


class LiveZ1Tests(unittest.TestCase):
    def setUp(self) -> None:
        self.tmp_dir = Path(tempfile.mkdtemp(prefix="z1_test_"))

    def tearDown(self) -> None:
        shutil.rmtree(self.tmp_dir, ignore_errors=True)

    def _make_client(self, ex: MockBinanceExchange) -> BinanceUmClient:
        return BinanceUmClient(
            api_key="test_api_key",
            api_secret="test_secret_key",
            account_type=ex.account_type,
            symbol="ETHUSDC",
            client_prefix="Z1B218",
            transport=ex.transport,
        )

    def test_compute_safe_order_qty_respects_ethusdc_min_notional(self) -> None:
        filters = SymbolFilters(
            symbol="ETHUSDC",
            tick_size=Decimal("0.01"),
            step_size=Decimal("0.001"),
            min_qty=Decimal("0.001"),
            min_notional=Decimal("20"),
            pct_up=Decimal("1.05"),
            pct_down=Decimal("0.95"),
        )
        self.assertEqual(Z1BotConfig().base_order_qty, 0.012)
        for px in (Decimal("1000"), Decimal("1350"), Decimal("1600"), Decimal("1999")):
            qty = compute_safe_order_qty(price=px, filters=filters, auto_min_notional=True, min_notional_usdc=Decimal("20.5"))
            self.assertGreaterEqual(qty * px, Decimal("20.5"))
            self.assertEqual(qty, filters.round_qty_up(Decimal("20.5") / px))
        # Min Notional mode strictly follows entered min_notional_usdc (not forced up by base_qty)
        self.assertEqual(
            compute_safe_order_qty(price=Decimal("2000"), filters=filters, base_qty=Decimal("0.050"), min_notional_usdc=Decimal("20.5"), auto_min_notional=True),
            Decimal("0.011"),
        )
        # Base Lot mode strictly follows entered base_qty
        fixed = compute_safe_order_qty(price=Decimal("1200"), filters=filters, base_qty=Decimal("0.015"), auto_min_notional=False)
        self.assertEqual(fixed, Decimal("0.015"))

    def test_account_mode_routing_and_hedge_vs_one_way_params(self) -> None:
        ex_std = MockBinanceExchange(account_type="STANDARD", dual_side=True)
        client_std = self._make_client(ex_std)
        self.assertEqual(client_std.resolve_position_mode(), "HEDGE")
        summary_std = client_std.fetch_account_summary()
        self.assertEqual(summary_std["equity"], 3100.0)
        client_std.place_limit_order(
            side="SELL", qty=Decimal("0.013"), price=Decimal("1650.00"), client_order_id="Z1B218_TP_HEDGE", reduce_only=True
        )
        placed = ex_std.orders["Z1B218_TP_HEDGE"]
        self.assertEqual(placed["positionSide"], "LONG")
        self.assertEqual(placed["reduceOnly"], "")
        self.assertTrue(any(p.startswith("/fapi/") for _, p in ex_std.calls))

        ex_pm = MockBinanceExchange(account_type="PORTFOLIO_MARGIN", dual_side=False)
        client_pm = self._make_client(ex_pm)
        self.assertEqual(client_pm.resolve_position_mode(), "ONE_WAY")
        summary_pm = client_pm.fetch_account_summary()
        self.assertEqual(summary_pm["uni_mmr"], 12.40)
        client_pm.place_limit_order(
            side="SELL", qty=Decimal("0.013"), price=Decimal("1650.00"), client_order_id="Z1B218_TP_ONEWAY", reduce_only=True
        )
        placed_pm = ex_pm.orders["Z1B218_TP_ONEWAY"]
        self.assertEqual(placed_pm["positionSide"], "BOTH")
        self.assertEqual(placed_pm["reduceOnly"], "true")
        self.assertTrue(any(p.startswith("/papi/v1/um/") for _, p in ex_pm.calls))

    def test_managed_only_isolation_and_full_cycle_with_restart(self) -> None:
        ex = MockBinanceExchange(account_type="PORTFOLIO_MARGIN", dual_side=False, foreign_pos_qty=1.50)
        client = self._make_client(ex)
        ledger = Z1Ledger(self.tmp_dir / "state.db")
        engine = Z1GridEngine(
            config=Z1BotConfig(),
            client=client,
            ledger=ledger,
            clock_ms_fn=lambda: 1_900_000_000_000,
        )

        # Foreign order cannot be touched directly by client guard
        with self.assertRaises(ValueError):
            client.cancel_owned_order("MANUAL_ORDER_XYZ")

        engine.start()
        snap1 = engine.tick_once()
        self.assertEqual(snap1["telemetry"]["signal_value"], 1)
        # Foreign 1.50 ETH position did NOT block Z1 from placing its first BUY order!
        self.assertEqual(snap1["bot_ledger"]["open_buy_orders"], 1)
        buy_lot = snap1["lots"][0]
        buy_cid = buy_lot["client_buy_id"]
        self.assertTrue(buy_cid.startswith("Z1B218_"))
        self.assertTrue(buy_cid.endswith("_BUY"))
        self.assertEqual(ex.orders[buy_cid]["timeInForce"], "GTX")

        # Fill BUY order on exchange -> next tick attaches Limit GTX TP SELL
        ex.fill_order(buy_cid, fill_price=1590.0, fee_usdc=0.004)
        snap2 = engine.tick_once()
        holding = [l for l in snap2["lots"] if l["lot_id"] == buy_lot["lot_id"]][0]
        self.assertEqual(holding["status"], "OPEN_TP")
        tp_cid = holding["client_sell_id"]
        self.assertTrue(tp_cid.startswith("Z1B218_"))
        self.assertTrue(tp_cid.endswith(f"_TP{buy_lot['lot_id']}"))
        self.assertGreater(float(holding["tp_price"]), 1590.0 * 1.0025)

        # Simulate full process restart against the exact same SQLite ledger
        ledger.close()
        ledger2 = Z1Ledger(self.tmp_dir / "state.db")
        engine2 = Z1GridEngine(
            config=Z1BotConfig(),
            client=client,
            ledger=ledger2,
            clock_ms_fn=lambda: 1_900_000_000_000,
        )
        engine2.start()
        ex.fill_order(tp_cid, fill_price=float(holding["tp_price"]), fee_usdc=0.004)
        snap3 = engine2.tick_once()
        self.assertEqual(snap3["bot_ledger"]["closed_trades"], 1)
        self.assertGreater(snap3["bot_ledger"]["bot_realized_cashflow"], 0.0)

        # Verify cancel_all_owned_orders leaves foreign order untouched & never calls bulk cancel
        cancel_res = engine2.cancel_all_owned_orders()
        self.assertFalse(ex.bulk_cancel_called)
        self.assertEqual(ex.orders["MANUAL_ORDER_XYZ"]["status"], "NEW")
        self.assertEqual(cancel_res["canceled_count"], snap3["bot_ledger"]["open_buy_orders"])
        ledger2.close()

    def test_gtx_rejection_zone_gate_and_percent_price_tp_deferral(self) -> None:
        ex = MockBinanceExchange(account_type="STANDARD", bid=1600.0, ask=1601.0, mark=1600.5)
        client = self._make_client(ex)
        ledger = Z1Ledger(self.tmp_dir / "z1_resilience.db")
        engine = Z1GridEngine(
            config=Z1BotConfig(),
            client=client,
            ledger=ledger,
            clock_ms_fn=lambda: 1_900_000_000_000,
        )
        engine.start()

        # Simulate -5022 Post-Only GTX rejection on BUY -> gracefully deferred, no crash
        ex.fail_next_gtx = True
        snap = engine.tick_once()
        self.assertIn("GTX_POST_ONLY_RETRY", snap["telemetry"]["entry_gate_reason"])
        self.assertEqual(snap["bot_ledger"]["open_buy_orders"], 0)

        # Seed a deep underwater HOLDING lot at 1950 while mark=1200 -> TP (>5% above mark) is deferred safely
        lot_id = ledger.create_buy_lot(client_buy_id="Z1B218_OLD", buy_order_id="888", price=1950.0, qty=0.011)
        ledger.mark_buy_filled(lot_id, filled_qty=0.011, avg_price=1950.0)
        ex.bid, ex.ask, ex.mark = 1200.0, 1201.0, 1200.5
        snap_deep = engine.tick_once()
        self.assertEqual(snap_deep["telemetry"]["deferred_tp_count"], 1)

        # Out-of-zone price above 2000 stops BUY orders cleanly
        ex.bid, ex.ask, ex.mark = 2150.0, 2151.0, 2150.5
        snap_high = engine.tick_once()
        self.assertIn("OUT_OF_ZONE", snap_high["telemetry"]["entry_gate_reason"])
        ledger.close()

    def test_web_app_http_lifecycle_ram_only_keys_and_js_syntax(self) -> None:
        html = render_dashboard_html()
        self.assertIn('id="botUpnl"', html)
        self.assertIn("Unrealized / Realized PnL", html)
        m = re.search(r"<script>(.*)</script>", html, flags=re.DOTALL)
        self.assertIsNotNone(m)
        js_file = self.tmp_dir / "dash.js"
        js_file.write_text(m.group(1), encoding="utf-8")
        proc = subprocess.run(["node", "--check", str(js_file)], capture_output=True, text=True, check=False)
        self.assertEqual(proc.returncode, 0, msg=proc.stderr)

        ex = MockBinanceExchange(account_type="PORTFOLIO_MARGIN")
        server, controller = create_app_server(
            host="127.0.0.1",
            port=0,
            data_dir=self.tmp_dir / "web_data",
            client_factory=lambda **kw: BinanceUmClient(
                api_key=kw["api_key"],
                api_secret=kw["api_secret"],
                account_type=kw["account_type"],
                symbol=kw["symbol"],
                client_prefix=kw["client_prefix"],
                transport=ex.transport,
            ),
            clock_ms_fn=lambda: 1_900_000_000_000,
        )
        t = threading.Thread(target=server.serve_forever, daemon=True)
        t.start()
        base = f"http://127.0.0.1:{server.server_port}"
        try:
            # Fetch dashboard HTML like a real browser -> check security headers & extract CSRF token
            with urllib.request.urlopen(base + "/", timeout=5) as root_resp:
                root_html = root_resp.read().decode("utf-8")
                self.assertEqual(root_resp.headers.get("X-Content-Type-Options"), "nosniff")
                self.assertEqual(root_resp.headers.get("X-Frame-Options"), "DENY")
                self.assertEqual(root_resp.headers.get("Referrer-Policy"), "no-referrer")
                self.assertIn("default-src 'self'", root_resp.headers.get("Content-Security-Policy") or "")
            csrf_match = re.search(r'var CSRF_TOKEN = ("[^"]+");', root_html)
            self.assertIsNotNone(csrf_match)
            csrf_token = json.loads(csrf_match.group(1))
            self.assertTrue(len(csrf_token) >= 20)

            def _req(
                method: str,
                path: str,
                body: dict | None = None,
                *,
                csrf: str | None = csrf_token,
                extra_headers: dict[str, str] | None = None,
            ) -> tuple[int, dict]:
                raw = json.dumps(body).encode("utf-8") if body is not None else b""
                req_headers = {"Content-Type": "application/json"}
                if method == "POST" and csrf is not None:
                    req_headers["X-Z1-CSRF"] = csrf
                if extra_headers:
                    req_headers.update(extra_headers)
                req = urllib.request.Request(
                    base + path,
                    data=raw if method == "POST" else None,
                    headers=req_headers,
                    method=method,
                )
                try:
                    with urllib.request.urlopen(req, timeout=5) as resp:
                        return int(resp.status), json.loads(resp.read().decode("utf-8"))
                except urllib.error.HTTPError as exc:
                    return int(exc.code), json.loads(exc.read().decode("utf-8"))

            # Missing CSRF token and cross-origin POSTs must be blocked with 403 Forbidden
            st_no_csrf, _ = _req("POST", "/api/start", csrf=None)
            self.assertEqual(st_no_csrf, 403)
            st_bad_origin, _ = _req("POST", "/api/start", extra_headers={"Origin": "https://evil.example"})
            self.assertEqual(st_bad_origin, 403)
            st_too_large, _ = _req("POST", "/api/login", body={"pad": "x" * 70_000})
            self.assertEqual(st_too_large, 413)

            # Starting before login is rejected with 401 when CSRF is valid
            st_unauth, _ = _req("POST", "/api/start")
            self.assertEqual(st_unauth, 401)

            # Login stores credentials only in RAM, never in /api/state or SQLite
            st_login, state = _req(
                "POST",
                "/api/login",
                {"api_key": "test_api_key", "api_secret": "test_secret_key", "account_type": "PORTFOLIO_MARGIN"},
            )
            self.assertEqual(st_login, 200)
            self.assertTrue(state["logged_in"])
            serialized = json.dumps(state)
            self.assertNotIn("test_api_key", serialized)
            self.assertNotIn("test_secret_key", serialized)

            # Start -> places order -> Cancel owned -> Stop -> Logout
            st_start, state_run = _req("POST", "/api/start")
            self.assertEqual(st_start, 200)
            self.assertTrue(state_run["telemetry"]["running"])
            self.assertEqual(state_run["bot_ledger"]["open_buy_orders"], 1)

            st_cancel, cancel_payload = _req("POST", "/api/cancel-owned")
            self.assertEqual(st_cancel, 200)
            self.assertEqual(cancel_payload["cancel_result"]["canceled_count"], 1)
            self.assertEqual(ex.orders["MANUAL_ORDER_XYZ"]["status"], "NEW")

            st_spd, state_spd = _req("POST", "/api/speed", {"poll_interval_sec": 0.25})
            self.assertEqual(st_spd, 200)
            self.assertEqual(state_spd["config"]["poll_interval_sec"], 0.25)

            # Live sizing switch: Base Lot (0.018 ETH) -> Min Notional (30 USDC)
            st_sz1, state_sz1 = _req("POST", "/api/sizing", {"auto_min_notional": False, "base_order_qty": 0.018})
            self.assertEqual(st_sz1, 200)
            self.assertFalse(state_sz1["config"]["auto_min_notional"])
            self.assertAlmostEqual(state_sz1["config"]["base_order_qty"], 0.018, places=6)
            self.assertAlmostEqual(state_sz1["telemetry"]["next_order_qty"], 0.018, places=6)

            st_sz2, state_sz2 = _req("POST", "/api/sizing", {"auto_min_notional": True, "min_notional_usdc": 30.0})
            self.assertEqual(st_sz2, 200)
            self.assertTrue(state_sz2["config"]["auto_min_notional"])
            self.assertAlmostEqual(state_sz2["config"]["min_notional_usdc"], 30.0, places=4)
            self.assertAlmostEqual(state_sz2["telemetry"]["next_order_qty"], 0.019, places=6)

            st_stop, state_stop = _req("POST", "/api/stop")
            self.assertEqual(st_stop, 200)
            self.assertFalse(state_stop["telemetry"]["running"])

            st_out, state_out = _req("POST", "/api/logout")
            self.assertEqual(st_out, 200)
            self.assertFalse(state_out["logged_in"])

            # Verify no API key/secret leaked anywhere in SQLite
            conn = sqlite3.connect(self.tmp_dir / "web_data" / "state.db")
            try:
                events_blob = "\n".join(str(r) for r in conn.execute("SELECT code, message FROM events").fetchall())
                self.assertNotIn("test_api_key", events_blob)
                self.assertNotIn("test_secret_key", events_blob)
            finally:
                conn.close()
        finally:
            server.shutdown()
            server.server_close()
            controller.shutdown()

    def test_fast_loop_keepalive_matched_trades_and_beta_analytics(self) -> None:
        from http.server import BaseHTTPRequestHandler, HTTPServer

        class _KeepAliveHandler(BaseHTTPRequestHandler):
            protocol_version = "HTTP/1.1"
            client_ports: set[int] = set()

            def log_message(self, format: str, *args: object) -> None:
                return

            def do_GET(self) -> None:
                self.client_ports.add(self.client_address[1])
                body = b'{"ok":true}'
                self.send_response(200)
                self.send_header("Content-Type", "application/json")
                self.send_header("Content-Length", str(len(body)))
                self.end_headers()
                self.wfile.write(body)

        srv = HTTPServer(("127.0.0.1", 0), _KeepAliveHandler)
        srv_t = threading.Thread(target=srv.serve_forever, daemon=True)
        srv_t.start()
        try:
            url = f"http://127.0.0.1:{srv.server_port}/ping"
            for _ in range(3):
                st, raw = _default_transport("GET", url, {}, 5.0)
                self.assertEqual(st, 200)
                self.assertEqual(json.loads(raw), {"ok": True})
            # Same keep-alive TCP socket port reused across consecutive GETs
            self.assertEqual(len(_KeepAliveHandler.client_ports), 1)
        finally:
            _drop_pooled_conn("http", f"127.0.0.1:{srv.server_port}")
            srv.shutdown()
            srv.server_close()

        clock = {"now": 1_900_000_000_000}
        ex = MockBinanceExchange(account_type="PORTFOLIO_MARGIN", bid=1590.0, ask=1591.0, mark=1590.5)
        client = self._make_client(ex)
        ledger = Z1Ledger(self.tmp_dir / "analytics.db")
        engine = Z1GridEngine(
            config=Z1BotConfig(poll_interval_sec=0.5),
            client=client,
            ledger=ledger,
            clock_ms_fn=lambda: clock["now"],
        )
        engine.start()
        engine.tick_once()
        calls_before = len(ex.calls)
        clock["now"] += 500
        # Steady-state fast tick while resting BUY is open must skip heavy userTrades/klines/account calls
        snap_idle = engine.tick_once()
        recent_paths = [p for _, p in ex.calls[calls_before:]]
        self.assertNotIn("/papi/v1/um/userTrades", recent_paths)
        self.assertNotIn("/fapi/v1/klines", recent_paths)
        self.assertNotIn("/papi/v1/account", recent_paths)
        self.assertGreaterEqual(snap_idle["telemetry"]["last_order_send_ms"], 0.0)
        self.assertGreaterEqual(snap_idle["telemetry"]["fast_poll_ms"], 0.0)

        # Fill BUY -> place TP -> advance ETH & fill TP -> record >= 3 snapshots for Beta & Equity vs ETH
        buy_cid = snap_idle["lots"][0]["client_buy_id"]
        ex.fill_order(buy_cid, fill_price=1590.0, fee_usdc=0.004)
        clock["now"] += 45_000
        ex.bid, ex.ask, ex.mark = 1605.0, 1606.0, 1605.5
        snap_hold = engine.tick_once()
        lot1 = [l for l in snap_hold["lots"] if l["client_buy_id"] == buy_cid][0]
        tp_cid = lot1["client_sell_id"]

        clock["now"] += 45_000
        ex.bid, ex.ask, ex.mark = 1625.0, 1626.0, 1625.5
        engine.tick_once()

        ex.fill_order(tp_cid, fill_price=float(lot1["tp_price"]), fee_usdc=0.004)
        clock["now"] += 45_000
        ex.bid, ex.ask, ex.mark = 1620.0, 1621.0, 1620.5
        snap_final = engine.tick_once()

        # Reconcile matched trades & check all 6 analytics sections
        matched = snap_final["matched_trades"]
        self.assertEqual(len(matched), 2)
        sides = {m["side"] for m in matched}
        self.assertEqual(sides, {"BUY", "SELL"})
        for m in matched:
            self.assertTrue(str(m["client_order_id"]).startswith("Z1B218_"))
            self.assertGreater(float(m["quote_qty"]), 0.0)

        ana = snap_final["analytics"]
        self.assertGreaterEqual(len(ana["weekly_realized_cf"]), 1)
        self.assertGreater(ana["weekly_mean_cf"], 0.0)
        self.assertGreaterEqual(len(ana["accumulated_cf_series"]), 1)
        self.assertGreater(ana["accumulated_cf_series"][-1]["cum_cf"], 0.0)
        self.assertGreaterEqual(len(ana["equity_vs_eth_series"]), 3)
        self.assertGreater(ana["capital_base_usd"], 0.0)
        self.assertGreater(ana["executed_volume"]["buy_volume_eth"], 0.0)
        self.assertGreater(ana["executed_volume"]["sell_volume_eth"], 0.0)
        self.assertGreater(ana["executed_volume"]["total_turnover_usdc"], 40.0)
        self.assertEqual(ana["executed_volume"]["matched_trade_count"], 2)
        self.assertEqual(ana["executed_volume"]["maker_trade_count"], 2)
        self.assertGreaterEqual(ana["beta"]["sample_count"], 3)
        self.assertIsInstance(ana["beta"]["realized_beta_vs_eth"], float)
        self.assertIsInstance(ana["beta"]["corr_vs_eth"], float)

        engine.close()
        ledger.close()

    def test_fill_during_cancel_race_preserves_filled_lot_and_arms_tp(self) -> None:
        ex = MockBinanceExchange(account_type="PORTFOLIO_MARGIN", bid=1590.0, ask=1591.0, mark=1590.5)
        client = self._make_client(ex)
        ledger = Z1Ledger(self.tmp_dir / "cancel_race.db")
        engine = Z1GridEngine(
            config=Z1BotConfig(),
            client=client,
            ledger=ledger,
            clock_ms_fn=lambda: 1_900_000_000_000,
        )
        engine.start()
        snap1 = engine.tick_once()
        buy_cid = snap1["lots"][0]["client_buy_id"]

        # Price moves above zone triggering cancel -> order fills right before cancel arrives (-2011)
        ex.bid, ex.ask, ex.mark = 2050.0, 2051.0, 2050.5
        ex.fill_on_next_cancel_cid = buy_cid
        snap2 = engine.tick_once()
        lot = [l for l in snap2["lots"] if l["client_buy_id"] == buy_cid][0]
        # Must NOT be marked CANCELED; must preserve filled buy qty as HOLDING with trade recorded
        self.assertEqual(lot["status"], "HOLDING")
        self.assertGreater(float(lot["filled_buy_qty"]), 0.0)
        self.assertEqual(len(snap2["matched_trades"]), 1)

        # Return inside zone -> next tick arms TP for the recovered HOLDING lot
        ex.bid, ex.ask, ex.mark = 1595.0, 1596.0, 1595.5
        snap3 = engine.tick_once()
        lot_armed = [l for l in snap3["lots"] if l["client_buy_id"] == buy_cid][0]
        self.assertEqual(lot_armed["status"], "OPEN_TP")
        tp_cid = lot_armed["client_sell_id"]

        # Race during cancel_all_owned_orders: TP fills right as cancel_all fires (-2011) -> lot CLOSED, not reverted!
        ex.fill_on_next_cancel_cid = tp_cid
        engine.cancel_all_owned_orders()
        lot_closed = ledger.get_lot(int(lot_armed["lot_id"]))
        assert lot_closed is not None
        self.assertEqual(lot_closed["status"], "CLOSED")
        self.assertGreater(float(lot_closed["realized_pnl_usd"]), 0.0)

        engine.close()
        ledger.close()

    def test_timeout_intent_persistence_and_orphan_adoption_prevent_duplicates(self) -> None:
        ex = MockBinanceExchange(account_type="PORTFOLIO_MARGIN", bid=1590.0, ask=1591.0, mark=1590.5)
        client = self._make_client(ex)
        ledger = Z1Ledger(self.tmp_dir / "orphan_recovery.db")
        engine = Z1GridEngine(
            config=Z1BotConfig(),
            client=client,
            ledger=ledger,
            clock_ms_fn=lambda: 1_900_000_000_000,
        )
        engine.start()

        # 1) Simulate read timeout AFTER Binance accepted the BUY order
        ex.timeout_after_accept_next_post = True
        with self.assertRaises(OSError):
            engine.tick_once()

        # Local SQLite must already hold the OPEN_BUY intent, and next tick must reconcile without duplicate BUY
        self.assertEqual(len(ledger.list_lots(("OPEN_BUY",))), 1)
        snap_recovered = engine.tick_once()
        bot_buy_orders = [
            o for cid, o in ex.orders.items() if cid.startswith("Z1B218_") and o["side"] == "BUY" and o["status"] == "NEW"
        ]
        self.assertEqual(len(bot_buy_orders), 1)
        self.assertEqual(snap_recovered["bot_ledger"]["open_buy_orders"], 1)
        self.assertTrue(bool(snap_recovered["lots"][0]["buy_order_id"]))

        # 2) Simulate an exchange-side orphan TP for an existing HOLDING lot absent from SQLite
        hold_lot_id = ledger.create_buy_lot(client_buy_id="Z1B218_HOLD", buy_order_id="777", price=1550.0, qty=0.015)
        ledger.mark_buy_filled(hold_lot_id, filled_qty=0.015, avg_price=1550.0)
        orphan_tp_cid = f"Z1B218_999002_TP{hold_lot_id}"
        ex.orders[orphan_tp_cid] = {
            "symbol": "ETHUSDC",
            "orderId": 888002,
            "clientOrderId": orphan_tp_cid,
            "side": "SELL",
            "positionSide": "BOTH",
            "type": "LIMIT",
            "timeInForce": "GTX",
            "price": "1575.00",
            "origQty": "0.015",
            "executedQty": "0",
            "avgPrice": "0",
            "cumQuote": "0",
            "status": "NEW",
        }
        engine.tick_once()
        lot_after = ledger.get_lot(hold_lot_id)
        assert lot_after is not None
        self.assertEqual(lot_after["status"], "OPEN_TP")
        self.assertEqual(lot_after["client_sell_id"], orphan_tp_cid)
        tp_orders_for_lot = [
            cid for cid, o in ex.orders.items() if cid.endswith(f"_TP{hold_lot_id}") and o["status"] == "NEW"
        ]
        self.assertEqual(tp_orders_for_lot, [orphan_tp_cid])

        engine.close()
        ledger.close()

    def test_partial_tp_fill_rearms_only_remaining_qty_and_computes_weighted_pnl(self) -> None:
        ex = MockBinanceExchange(account_type="PORTFOLIO_MARGIN", bid=1590.0, ask=1591.0, mark=1590.5)
        client = self._make_client(ex)
        ledger = Z1Ledger(self.tmp_dir / "partial_tp.db")
        engine = Z1GridEngine(
            config=Z1BotConfig(),
            client=client,
            ledger=ledger,
            clock_ms_fn=lambda: 1_900_000_000_000,
        )
        engine.start()
        lot_id = ledger.create_buy_lot(client_buy_id="Z1B218_PARTIAL", buy_order_id="501", price=1590.0, qty=0.020)
        ledger.mark_buy_filled(lot_id, filled_qty=0.020, avg_price=1590.0, buy_fee_usd=0.004)

        # Tick 1: places initial TP for full 0.020 ETH
        engine.tick_once()
        lot1 = ledger.get_lot(lot_id)
        assert lot1 is not None
        tp1_cid = lot1["client_sell_id"]
        self.assertEqual(Decimal(str(ex.orders[tp1_cid]["origQty"])), Decimal("0.02"))

        # Exchange partially fills 0.010 ETH @ 1615.00 and cancels remainder
        ex.partial_fill_and_cancel_order(tp1_cid, partial_qty=0.010, fill_price=1615.00, fee_usdc=0.002)

        # Tick 2: reconciles partial fill and re-arms TP for ONLY remaining 0.010 ETH (never 0.020!)
        engine.tick_once()
        lot2 = ledger.get_lot(lot_id)
        assert lot2 is not None
        self.assertEqual(lot2["status"], "OPEN_TP")
        self.assertAlmostEqual(float(lot2["filled_sell_qty"]), 0.010, places=6)
        tp2_cid = lot2["client_sell_id"]
        self.assertNotEqual(tp2_cid, tp1_cid)
        self.assertEqual(Decimal(str(ex.orders[tp2_cid]["origQty"])), Decimal("0.01"))

        # Tick 3: remaining 0.010 ETH fills @ 1625.00 -> weighted exit = 1620.00, net PnL = (1620-1590)*0.02 - 0.008 = 0.592
        ex.fill_order(tp2_cid, fill_price=1625.00, fee_usdc=0.002)
        engine.tick_once()
        lot3 = ledger.get_lot(lot_id)
        assert lot3 is not None
        self.assertEqual(lot3["status"], "CLOSED")
        self.assertAlmostEqual(float(lot3["filled_sell_qty"]), 0.020, places=6)
        self.assertAlmostEqual(float(lot3["avg_exit_price"]), 1620.00, places=4)
        self.assertAlmostEqual(float(lot3["realized_pnl_usd"]), 0.592, places=6)

        engine.close()
        ledger.close()

    def test_config_non_finite_rejection_remote_guard_latest_snapshots_and_1021_resync(self) -> None:
        # 1) Non-finite config values must be rejected so max_open_qty / zone cannot be bypassed
        for bad_kwargs in (
            {"max_open_qty": float("inf")},
            {"zone_high": float("inf")},
            {"zone_low": float("nan")},
            {"poll_interval_sec": float("nan")},
            {"base_order_qty": float("inf")},
        ):
            with self.assertRaises(ValueError):
                Z1BotConfig(**bad_kwargs)

        # 2) run_z1_bot.py must refuse non-loopback host without --allow-remote
        script_path = Path(__file__).resolve().parents[2] / "scripts" / "run_z1_bot.py"
        proc = subprocess.run(
            [sys.executable, str(script_path), "--host", "0.0.0.0", "--no-browser"],
            capture_output=True,
            text=True,
            check=False,
        )
        self.assertNotEqual(proc.returncode, 0)
        self.assertIn("--allow-remote", proc.stderr)

        # 3) equity_snapshots analytics must sample the entire retained history, preserving both endpoints
        ledger = Z1Ledger(self.tmp_dir / "latest_snaps.db")
        base_ms = 1_900_000_000_000
        for i in range(750):
            ledger.record_equity_snapshot(
                ts_ms=base_ms + i * 35_000,
                eth_price=1000.0 + float(i),
                max_open_qty=0.20,
                zone_low=1000.0,
                zone_high=2000.0,
                force=True,
            )
        ana = ledger.analytics(current_price=1749.0, max_open_qty=0.20, zone_low=1000.0, zone_high=2000.0)
        eq_series = ana["equity_vs_eth_series"]
        self.assertEqual(len(eq_series), 720)
        self.assertAlmostEqual(float(eq_series[0]["eth_price"]), 1000.0, places=2)
        self.assertAlmostEqual(float(eq_series[-1]["eth_price"]), 1749.0, places=2)
        ledger.close()

        # 4) Binance -1021 timestamp drift triggers automatic /fapi/v1/time re-sync and succeeds on retry
        ex = MockBinanceExchange(account_type="PORTFOLIO_MARGIN")
        client = self._make_client(ex)
        self.assertEqual(client.recv_window, 15000)
        ex.fail_next_signed_1021 = True
        mode = client.resolve_position_mode()
        self.assertEqual(mode, "ONE_WAY")
        self.assertIn(("GET", "/fapi/v1/time"), ex.calls)
        self.assertGreater(client._last_time_sync_mono, 0.0)

        # 5) Rate-limit (429/418) exponential backoff scales and caps safely
        rl_exc = BinanceApiError(429, -1003, "Too many requests", "/papi/v1/um/openOrders")
        b1 = Z1WebController._compute_backoff_sec(0.5, 1, rl_exc)
        b3 = Z1WebController._compute_backoff_sec(0.5, 3, rl_exc)
        b9 = Z1WebController._compute_backoff_sec(0.5, 9, rl_exc)
        self.assertEqual(b1, 1.0)
        self.assertEqual(b3, 4.0)
        self.assertEqual(b9, 30.0)

    def test_pre_stages_resting_lower_bid_when_top_of_book_in_spacing_band(self) -> None:
        ex = MockBinanceExchange(account_type="PORTFOLIO_MARGIN", bid=1671.44, ask=1671.45, mark=1671.07)
        client = self._make_client(ex)
        ledger = Z1Ledger(self.tmp_dir / "resting_bid.db")
        cid1 = ledger.next_client_id("BUY")
        lot1 = ledger.create_buy_lot(client_buy_id=cid1, buy_order_id="101", price=1670.93, qty=0.013)
        ledger.mark_buy_filled(lot1, filled_qty=0.013, avg_price=1670.93)
        tp1_cid = ledger.next_client_id(f"TP{lot1}")
        ledger.attach_tp_order(lot1, client_sell_id=tp1_cid, sell_order_id="102", tp_price=1696.67)
        ex.orders[tp1_cid] = {
            "symbol": "ETHUSDC",
            "orderId": 102,
            "clientOrderId": tp1_cid,
            "side": "SELL",
            "positionSide": "BOTH",
            "reduceOnly": "true",
            "type": "LIMIT",
            "timeInForce": "GTX",
            "price": "1696.67",
            "origQty": "0.013",
            "executedQty": "0",
            "avgPrice": "0",
            "cumQuote": "0",
            "status": "NEW",
        }

        engine = Z1GridEngine(
            config=Z1BotConfig(),
            client=client,
            ledger=ledger,
            clock_ms_fn=lambda: 1_900_000_000_000,
        )
        engine.start()
        snap = engine.tick_once()
        # Instead of waiting in SPACING_LOCK, the next lower Limit GTX BUY must rest on the book!
        self.assertEqual(snap["bot_ledger"]["open_buy_orders"], 1)
        buy_lots = [l for l in snap["lots"] if l["status"] == "OPEN_BUY"]
        self.assertEqual(len(buy_lots), 1)
        from alpha_mining.strategy.lgb154 import within_spacing

        resting_px = float(buy_lots[0]["target_buy_price"])
        sp_pct = float(snap["telemetry"]["spacing_pct"])
        self.assertLess(resting_px, 1670.93)
        self.assertFalse(within_spacing(resting_px, 1670.93, sp_pct, 0.01))
        self.assertTrue(within_spacing(resting_px + 0.01, 1670.93, sp_pct, 0.01))
        resting_cid = buy_lots[0]["client_buy_id"]

        # Micro jitter in bid keeps the exact same resting order on-book (preserves Maker queue FIFO)
        ex.bid, ex.ask, ex.mark = 1672.10, 1672.11, 1672.00
        snap2 = engine.tick_once()
        buy_lots2 = [l for l in snap2["lots"] if l["status"] == "OPEN_BUY"]
        self.assertEqual(buy_lots2[0]["client_buy_id"], resting_cid)
        engine.close()
        ledger.close()

    def test_papi_2013_orderid_fallback_lag_grace_and_missed_fill_recovery(self) -> None:
        # 1) origClientOrderId returns -2013 after fill while orderId succeeds -> falls back cleanly
        ex = MockBinanceExchange(account_type="PORTFOLIO_MARGIN", bid=1590.0, ask=1591.0, mark=1590.5, foreign_pos_qty=0.143)
        client = self._make_client(ex)
        ledger = Z1Ledger(self.tmp_dir / "papi_reconcile.db")
        engine = Z1GridEngine(
            config=Z1BotConfig(),
            client=client,
            ledger=ledger,
            clock_ms_fn=lambda: 1_900_000_000_000,
        )
        engine.start()
        snap1 = engine.tick_once()
        buy_lot1 = snap1["lots"][0]
        cid1 = buy_lot1["client_buy_id"]
        oid1 = str(ex.orders[cid1]["orderId"])
        ex.fill_order(cid1, fill_price=1590.0, fee_usdc=0.0)
        ex.hide_orig_cid_lookup.add(cid1)
        snap2 = engine.tick_once()
        lot1_after = ledger.get_lot(int(buy_lot1["lot_id"]))
        assert lot1_after is not None
        self.assertEqual(lot1_after["status"], "OPEN_TP")

        # 2) Even BOTH origClientOrderId and orderId return -2013 and userTrades lags 1 tick -> stays OPEN_BUY (never CANCELED!)
        buy_lots_active = [l for l in snap2["lots"] if l["status"] == "OPEN_BUY"]
        self.assertEqual(len(buy_lots_active), 1)
        cid2 = buy_lots_active[0]["client_buy_id"]
        lot2_id = int(buy_lots_active[0]["lot_id"])
        oid2 = str(ex.orders[cid2]["orderId"])
        ex.orders[cid2]["status"] = "FILLED"
        ex.orders[cid2]["executedQty"] = ex.orders[cid2]["origQty"]
        ex.hide_orig_cid_lookup.add(cid2)
        ex.hide_order_id_lookup.add(oid2)
        engine.reconcile_owned_orders()
        lot2_mid = ledger.get_lot(lot2_id)
        assert lot2_mid is not None
        self.assertEqual(lot2_mid["status"], "OPEN_BUY")

        # Immediate tick within 5s throttle skips hammering REST; once 5s elapses, orderId/userTrades catches up cleanly
        ex.hide_order_id_lookup.discard(oid2)
        engine.reconcile_owned_orders()
        self.assertEqual(ledger.get_lot(lot2_id)["status"], "OPEN_BUY")
        engine._last_reconcile_missing_mono = 0.0
        snap3 = engine.tick_once()
        lot2_after = ledger.get_lot(lot2_id)
        assert lot2_after is not None
        self.assertEqual(lot2_after["status"], "OPEN_TP")
        engine.close()

        # 3) Startup recovery restores historical prematurely-CANCELED lots with real orderIds up to exchange_pos_qty
        cid_hist = ledger.next_client_id("BUY")
        hist_id = ledger.create_buy_lot(client_buy_id=cid_hist, buy_order_id="777888", price=1648.20, qty=0.013)
        ledger.mark_buy_canceled(hist_id)
        ex.user_trades.append(
            {
                "id": 999888,
                "orderId": 777888,
                "symbol": "ETHUSDC",
                "side": "BUY",
                "price": "1648.20",
                "qty": "0.013",
                "commission": "0",
                "commissionAsset": "USDC",
                "realizedPnl": "0",
                "maker": True,
                "time": 1_796_247_921_000,
            }
        )
        engine2 = Z1GridEngine(
            config=Z1BotConfig(),
            client=client,
            ledger=ledger,
            clock_ms_fn=lambda: 1_900_000_000_000,
        )
        ex.bid, ex.ask, ex.mark = 1645.0, 1646.0, 1645.5
        engine2.start()
        snap_rec = engine2.tick_once()
        hist_after = ledger.get_lot(hist_id)
        assert hist_after is not None
        self.assertEqual(hist_after["status"], "OPEN_TP")
        self.assertAlmostEqual(float(hist_after["filled_buy_qty"]), 0.013, places=6)
        self.assertGreater(float(snap_rec["bot_ledger"]["bot_open_qty"]), 0.026)

        # Idle socket TTL drops stale Keep-Alive before POST
        from alpha_mining.live_z1.exchange_client import _TLS_POOL, _drop_pooled_conn, _get_pooled_conn
        c_old = _get_pooled_conn("http", "127.0.0.1:9999", 5.0)
        _TLS_POOL.conns[("http", "127.0.0.1:9999")] = (c_old, 0.0)
        c_new = _get_pooled_conn("http", "127.0.0.1:9999", 5.0, max_idle_sec=5.0)
        self.assertIsNot(c_old, c_new)
        _drop_pooled_conn("http", "127.0.0.1:9999")

        engine2.close()
        ledger.close()

    def test_early_exit_limit_gtx_above_cost_and_accounting(self) -> None:
        ex = MockBinanceExchange(account_type="PORTFOLIO_MARGIN", bid=1590.0, ask=1591.0, mark=1590.5)
        client = self._make_client(ex)
        ledger = Z1Ledger(self.tmp_dir / "early_exit.db")
        engine = Z1GridEngine(
            config=Z1BotConfig(tp_mode="fixed"),
            client=client,
            ledger=ledger,
            clock_ms_fn=lambda: 1_900_000_000_000,
        )
        engine.start()
        # Seed a recovered HOLDING lot bought at 1636.26 with TP initially placed high at 1661.46
        cid_buy = ledger.next_client_id("BUY")
        lot_id = ledger.create_buy_lot(client_buy_id=cid_buy, buy_order_id="8801", price=1636.26, qty=0.013)
        ledger.mark_buy_filled(lot_id, filled_qty=0.013, avg_price=1636.26)
        ledger.log_event("BUY_FILL_RECOVERED", f"Recovered missed BUY fill for lot #{lot_id} ({cid_buy}, orderId=8801): 0.0130 ETH @ 1636.26")
        ex.bid, ex.ask, ex.mark = 1657.63, 1657.64, 1657.69
        snap1 = engine.tick_once()
        lot1 = ledger.get_lot(lot_id)
        assert lot1 is not None
        self.assertGreater(float(lot1["tp_price"]), 1660.0)

        # Queue empty-list -> resolves BUY_FILL_RECOVERED automatically and replaces high TP with fast Limit GTX near Ask
        res = engine.request_early_exit(None, min_profit_pct=0.05)
        self.assertEqual(res["queued_lot_ids"], [lot_id])
        snap2 = engine.tick_once()
        lot2 = ledger.get_lot(lot_id)
        assert lot2 is not None
        self.assertEqual(lot2["status"], "OPEN_TP")
        self.assertAlmostEqual(float(lot2["tp_price"]), 1657.64, places=2)
        self.assertEqual(ex.orders[lot2["client_sell_id"]]["timeInForce"], "GTX")

        # If price drops below cost floor (1636.26 * 1.0005 = 1637.08), reprices down ONLY to floor (never sells at a loss)
        ex.bid, ex.ask, ex.mark = 1620.00, 1620.01, 1620.00
        engine._early_exit_last_reprice_mono[lot_id] = 0.0
        engine.tick_once()
        lot3 = ledger.get_lot(lot_id)
        assert lot3 is not None
        self.assertGreaterEqual(float(lot3["tp_price"]), 1637.08)

        # Fill Limit GTX exit -> marks CLOSED, records trade, updates realized PnL, clears early_exit_lots
        ex.fill_order(str(lot3["client_sell_id"]), fill_price=float(lot3["tp_price"]), fee_usdc=0.0)
        snap4 = engine.tick_once()
        lot4 = ledger.get_lot(lot_id)
        assert lot4 is not None
        self.assertEqual(lot4["status"], "CLOSED")
        self.assertGreater(float(lot4["realized_pnl_usd"]), 0.0)
        self.assertEqual(snap4["early_exit_lots"], [])
        self.assertGreater(float(snap4["bot_ledger"]["bot_realized_cashflow"]), 0.0)

        engine.close()
        ledger.close()


if __name__ == "__main__":
    unittest.main()
