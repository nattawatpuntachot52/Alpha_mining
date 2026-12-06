"""Regression tests for Plan Z1 Bot Capital management, Price-Zone Heatmap, and War Room UI."""

from __future__ import annotations

import json
from pathlib import Path
import re
import shutil
import subprocess
import sys
import tempfile
import threading
import unittest
import urllib.error
import urllib.request

_PYTHON_SRC = Path(__file__).resolve().parents[1]
if str(_PYTHON_SRC) not in sys.path:
    sys.path.insert(0, str(_PYTHON_SRC))

from alpha_mining.live_z1.exchange_client import BinanceUmClient
from alpha_mining.live_z1.ledger import Z1Ledger
from alpha_mining.live_z1.web_app import create_app_server, render_dashboard_html
from test_live_z1 import MockBinanceExchange


class LiveZ1WarRoomAndZonesTests(unittest.TestCase):
    def setUp(self) -> None:
        self.tmp_dir = Path(tempfile.mkdtemp(prefix="z1_warroom_"))

    def tearDown(self) -> None:
        shutil.rmtree(self.tmp_dir, ignore_errors=True)

    def test_capital_adjustments_persist_and_validate(self) -> None:
        db_path = self.tmp_dir / "cap.db"
        ledger = Z1Ledger(db_path)
        self.assertEqual(ledger.get_capital_base_usdc(), 750.0)

        # Add +250 -> 1000
        res1 = ledger.adjust_capital(250.0, mode="add", note="round2", ts_ms=1_800_000_001_000)
        self.assertEqual(res1["capital_before_usdc"], 750.0)
        self.assertEqual(res1["capital_after_usdc"], 1000.0)
        self.assertEqual(res1["delta_usdc"], 250.0)
        self.assertEqual(ledger.get_capital_base_usdc(), 1000.0)

        # Set exact 1500
        res2 = ledger.adjust_capital(1500.0, mode="set", note="rebaseline", ts_ms=1_800_000_002_000)
        self.assertEqual(res2["capital_before_usdc"], 1000.0)
        self.assertEqual(res2["capital_after_usdc"], 1500.0)
        self.assertEqual(res2["delta_usdc"], 500.0)

        # Validation rejects invalid modes, zero/NaN, and sub-$1 resulting capital
        with self.assertRaises(ValueError):
            ledger.adjust_capital(100.0, mode="invalid")
        with self.assertRaises(ValueError):
            ledger.adjust_capital(0.0, mode="add")
        with self.assertRaises(ValueError):
            ledger.adjust_capital(-1500.0, mode="add")
        with self.assertRaises(ValueError):
            ledger.adjust_capital(float("nan"), mode="set")
        with self.assertRaises(ValueError):
            ledger.adjust_capital(-50.0, mode="set")

        # Persists cleanly across DB close/reopen
        ledger.close()
        ledger2 = Z1Ledger(db_path)
        self.assertEqual(ledger2.get_capital_base_usdc(), 1500.0)
        events = ledger2.list_capital_events()
        self.assertEqual(len(events), 2)
        self.assertEqual(events[0]["mode"], "SET")
        self.assertEqual(events[0]["capital_after_usdc"], 1500.0)
        self.assertEqual(events[1]["mode"], "ADD")
        self.assertEqual(events[1]["delta_usdc"], 250.0)
        ana = ledger2.analytics(current_price=1400.0, max_open_qty=0.25, zone_low=1000.0, zone_high=2000.0)
        self.assertEqual(ana["capital_base_usd"], 1500.0)
        self.assertEqual(len(ana["capital_events"]), 2)
        ledger2.close()

    def test_price_zone_profile_groups_entries_exits_and_holdings(self) -> None:
        ledger = Z1Ledger(self.tmp_dir / "zones.db")

        # 3 closed lots concentrated around 1300-1320 (entry) -> 1320-1340 (exit)
        for idx, (ep, xp, qty) in enumerate(
            [(1305.0, 1322.0, 0.03), (1312.0, 1328.0, 0.03), (1315.0, 1332.0, 0.03)],
            start=1,
        ):
            lid = ledger.create_buy_lot(client_buy_id=f"Z1B218_E{idx}", buy_order_id=str(idx), price=ep, qty=qty)
            ledger.mark_buy_filled(lid, filled_qty=qty, avg_price=ep, buy_fee_usd=0.002)
            ledger.attach_tp_order(lid, client_sell_id=f"Z1B218_X{idx}", sell_order_id=str(100 + idx), tp_price=xp)
            ledger.mark_tp_filled(lid, filled_sell_qty=qty, avg_exit_price=xp, sell_fee_usd=0.002)

        # 1 active OPEN_TP lot bought at 1605 with TP resting at 1630
        hold_id = ledger.create_buy_lot(client_buy_id="Z1B218_HOLD", buy_order_id="201", price=1605.0, qty=0.05)
        ledger.mark_buy_filled(hold_id, filled_qty=0.05, avg_price=1605.0, buy_fee_usd=0.003)
        ledger.attach_tp_order(hold_id, client_sell_id="Z1B218_HOLD_TP", sell_order_id="202", tp_price=1630.0)

        # 1 canceled buy lot (unfilled) must be ignored
        canc_id = ledger.create_buy_lot(client_buy_id="Z1B218_CANC", buy_order_id="203", price=1200.0, qty=0.02)
        ledger.mark_buy_canceled(canc_id)

        prof = ledger.price_zone_profile(bin_size=20.0, current_price=1318.0, zone_low=1000.0, zone_high=2000.0)
        self.assertEqual(prof["total_entries"], 4)
        self.assertEqual(prof["total_exits"], 3)
        self.assertEqual(prof["total_active_lots"], 1)
        self.assertEqual(prof["total_pending_tps"], 1)
        self.assertEqual(len(prof["order_points"]), 4)
        self.assertAlmostEqual(prof["min_exec_price"], 1305.0, places=2)
        self.assertAlmostEqual(prof["max_exec_price"], 1605.0, places=2)

        # Descending price order
        lows = [b["bin_low"] for b in prof["bins"]]
        self.assertEqual(lows, sorted(lows, reverse=True))

        # Top CF bin must be 1320-1340 (all 3 profitable exits landed there)
        self.assertIsNotNone(prof["top_cf_bin"])
        self.assertEqual(prof["top_cf_bin"]["bin_low"], 1320.0)
        self.assertEqual(prof["top_cf_bin"]["exit_count"], 3)
        self.assertGreater(prof["top_cf_bin"]["realized_cf_usd"], 1.0)

        # Heaviest holding bin must be 1600-1620
        self.assertIsNotNone(prof["heaviest_hold_bin"])
        self.assertEqual(prof["heaviest_hold_bin"]["bin_low"], 1600.0)
        self.assertAlmostEqual(prof["heaviest_hold_bin"]["active_hold_qty"], 0.05, places=6)

        # Live price sector 1300-1320 flagged cleanly
        live_bins = [b for b in prof["bins"] if b["is_live_sector"]]
        self.assertEqual(len(live_bins), 1)
        self.assertEqual(live_bins[0]["bin_low"], 1300.0)

        # Coarser $50 bin merges 1300-1350 into one super-hot POC sector (3 entries + 3 exits = 6 legs)
        prof50 = ledger.price_zone_profile(bin_size=50.0, current_price=1318.0)
        self.assertEqual(prof50["poc_bin"]["bin_low"], 1300.0)
        self.assertEqual(prof50["poc_bin"]["total_orders"], 6)

        # list_snapshot_lots never lets CANCELED noise crowd out active HOLDING/OPEN_TP lots
        for i in range(260):
            cid = ledger.create_buy_lot(client_buy_id=f"Z1B218_NOISE_{i}", buy_order_id=f"9{i}", price=1100.0, qty=0.01)
            ledger.mark_buy_canceled(cid)
        vis = ledger.list_snapshot_lots(closed_limit=50)
        vis_ids = {int(l["lot_id"]) for l in vis}
        self.assertIn(hold_id, vis_ids)
        self.assertTrue(all(l["status"] != "CANCELED" for l in vis))
        ledger.close()

    def test_http_api_capital_and_warroom_dashboard_markup_and_js(self) -> None:
        html = render_dashboard_html("test_csrf_token_1234567890")
        for expected in (
            "B-206 signal · Hooke spring 5m",
            'id="botUpnl"',
            "Unrealized / Realized PnL",
            'id="viewCommand"',
            'id="viewSectors"',
            'id="viewSettings"',
            'id="navSettings"',
            'id="btnAddCapital"',
            'id="btnSetCapital"',
            'id="liveCapInput"',
            'id="chartCorridor"',
            'id="chartSectorMap"',
            'id="sectorTableBody"',
        ):
            self.assertIn(expected, html)
        self.assertNotIn("B-218 Live Robot", html)
        # Capital and Margin Guardian controls must reside inside Settings view (after viewSettings start)
        settings_idx = html.index('id="viewSettings"')
        self.assertGreater(html.index('id="btnAddCapital"'), settings_idx)
        self.assertGreater(html.index('id="mgEnabled"'), settings_idx)
        # Uniform non-scroll panels: zero internal overflow-y:auto boxes inside cards
        self.assertNotIn("overflow-y: auto", html)
        self.assertNotIn("overflow-y:auto", html)

        # Verify single JS script compiles cleanly under Node
        m = re.search(r"<script>(.*)</script>", html, flags=re.DOTALL)
        self.assertIsNotNone(m)
        js_file = self.tmp_dir / "warroom.js"
        js_file.write_text(m.group(1), encoding="utf-8")
        proc = subprocess.run(["node", "--check", str(js_file)], capture_output=True, text=True, check=False)
        self.assertEqual(proc.returncode, 0, msg=proc.stderr)

        # Spin up local app server & verify /api/capital security + mutation
        ex = MockBinanceExchange(account_type="PORTFOLIO_MARGIN")
        server, controller = create_app_server(
            host="127.0.0.1",
            port=0,
            data_dir=self.tmp_dir / "srv_data",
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
            csrf = controller.csrf_token

            def _post(path: str, body: dict, *, send_csrf: bool = True) -> tuple[int, dict]:
                headers = {"Content-Type": "application/json"}
                if send_csrf:
                    headers["X-Z1-CSRF"] = csrf
                req = urllib.request.Request(
                    base + path,
                    data=json.dumps(body).encode("utf-8"),
                    headers=headers,
                    method="POST",
                )
                try:
                    with urllib.request.urlopen(req, timeout=5) as resp:
                        return int(resp.status), json.loads(resp.read().decode("utf-8"))
                except urllib.error.HTTPError as exc:
                    return int(exc.code), json.loads(exc.read().decode("utf-8"))

            # Reject missing CSRF (403) and unauthenticated (401)
            st_no_csrf, _ = _post("/api/capital", {"mode": "add", "amount_usdc": 250}, send_csrf=False)
            self.assertEqual(st_no_csrf, 403)
            st_unauth, _ = _post("/api/capital", {"mode": "add", "amount_usdc": 250})
            self.assertEqual(st_unauth, 401)

            # Login with custom initial capital 900
            st_in, state_in = _post(
                "/api/login",
                {
                    "api_key": "test_api_key",
                    "api_secret": "test_secret_key",
                    "account_type": "PORTFOLIO_MARGIN",
                    "initial_capital_usdc": 900,
                },
            )
            self.assertEqual(st_in, 200)
            self.assertEqual(state_in["analytics"]["capital_base_usd"], 900.0)

            # Add +350 USDC -> 1250 USDC & update Max Bot Cap to 0.35 ETH
            st_cap, cap_res = _post(
                "/api/capital",
                {"mode": "add", "amount_usdc": 350, "note": "war chest boost", "max_open_qty": 0.35},
            )
            self.assertEqual(st_cap, 200)
            self.assertEqual(cap_res["capital_result"]["capital_after_usdc"], 1250.0)
            self.assertEqual(cap_res["capital_result"]["max_open_qty"], 0.35)
            self.assertEqual(cap_res["state"]["analytics"]["capital_base_usd"], 1250.0)
            self.assertEqual(cap_res["state"]["config"]["max_open_qty"], 0.35)
            self.assertIn("price_zone_profile", cap_res["state"]["analytics"])

            # Bad input rejected cleanly with 400
            st_bad, _ = _post("/api/capital", {"mode": "set", "amount_usdc": -10})
            self.assertEqual(st_bad, 400)
        finally:
            server.shutdown()
            server.server_close()
            controller.shutdown()


if __name__ == "__main__":
    unittest.main()
