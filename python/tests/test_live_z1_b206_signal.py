"""Offline checks for the B-206 signal-only adaptation of Plan Z1."""

from __future__ import annotations

import json
import math
from pathlib import Path
import sys
import tempfile
import unittest

_PYTHON_SRC = Path(__file__).resolve().parents[1]
if str(_PYTHON_SRC) not in sys.path:
    sys.path.insert(0, str(_PYTHON_SRC))

from alpha_mining.live_z1.engine import Z1BotConfig, Z1GridEngine
from alpha_mining.live_z1.exchange_client import BinanceUmClient
from alpha_mining.live_z1.ledger import Z1Ledger
from alpha_mining.live_z1.web_app import Z1WebController, render_dashboard_html
from alpha_mining.strategy.lgb154 import Bar, create_signal_provider
from test_live_z1 import MockBinanceExchange


class LiveZ1B206SignalTests(unittest.TestCase):
    def setUp(self) -> None:
        temporary = tempfile.TemporaryDirectory(prefix="z1_b206_signal_")
        self.addCleanup(temporary.cleanup)
        self.tmp_dir = Path(temporary.name)

    def test_default_matches_catalog_signal_and_preserves_other_settings(self) -> None:
        model_dir = (
            _PYTHON_SRC.parent / "beta_mining" / "models"
            / "beta_206_tf5m_spring_hooke_45_0_5_0_6_atr_60_4_5_0_35_1_40_net_d"
        )
        spec = json.loads((model_dir / "spec.json").read_text(encoding="utf-8"))
        config = Z1BotConfig().to_dict()
        self.assertEqual(config.pop("signal_spec"), spec["signal_name"])
        self.assertEqual(config.pop("spacing_spec"), spec["spacing_spec"])
        self.assertEqual(config.pop("tp_mode"), spec["tp_mode_label"])
        self.assertEqual(config, {
            "symbol": "ETHUSDC", "zone_high": 2000.0, "zone_low": 1000.0,
            "max_open_qty": 0.20, "base_order_qty": 0.012,
            "auto_min_notional": True, "min_notional_usdc": 20.5,
            "tp_net_pct": 1.5, "tp_fee_buffer_pct": 0.05,
            "time_in_force": "GTX", "client_prefix": "Z1B218",
            "poll_interval_sec": 0.5, "account_refresh_sec": 4.0,
        })

    def test_login_uses_new_signal_and_keeps_operator_settings(self) -> None:
        exchange = MockBinanceExchange(account_type="STANDARD")
        controller = Z1WebController(
            data_dir=self.tmp_dir,
            client_factory=lambda **kwargs: BinanceUmClient(**kwargs, transport=exchange.transport),
            clock_ms_fn=lambda: 1_900_000_000_000,
        )
        self.addCleanup(controller.shutdown)
        overrides = {
            "symbol": "ETHUSDC", "zone_low": 1100.0, "zone_high": 1900.0,
            "max_open_qty": 0.18, "base_order_qty": 0.015,
            "auto_min_notional": False, "min_notional_usdc": 21.0,
            "tp_net_pct": 1.8, "tp_fee_buffer_pct": 0.06,
            "time_in_force": "GTC", "poll_interval_sec": 1.0,
        }
        state = controller.login({
            **overrides, "api_key": "test_api_key", "api_secret": "test_secret_key",
            "account_type": "STANDARD",
        }, start_worker=False)
        self.assertEqual(state["config"]["signal_spec"], "tf5m:spring_hooke_45_-0.5_0.6")
        for key, value in overrides.items():
            self.assertEqual(state["config"][key], value, key)
        self.assertEqual(state["config"]["spacing_spec"], "atr_60_4.5_0.35_1.40")
        self.assertEqual(state["config"]["tp_mode"], "net_dyn")
        self.assertEqual(state["config"]["client_prefix"], "Z1B218")
        self.assertEqual(state["account_type"], "STANDARD")
        self.assertFalse(state["telemetry"]["running"])
        self.assertFalse(any(method == "POST" for method, _ in exchange.calls))
        html = render_dashboard_html()
        self.assertIn("B-206 signal · Hooke spring 5m", html)
        self.assertNotIn("B-218 Live Robot", html)

    def test_signal_uses_only_closed_five_minute_candles(self) -> None:
        exchange = MockBinanceExchange()
        client = BinanceUmClient(
            api_key="test_api_key", api_secret="test_secret_key", transport=exchange.transport,
        )
        ledger = Z1Ledger(self.tmp_dir / "state.db")
        self.addCleanup(ledger.close)
        now_ms = [0]
        engine = Z1GridEngine(
            config=Z1BotConfig(), client=client, ledger=ledger,
            clock_ms_fn=lambda: now_ms[0],
        )
        self.addCleanup(engine.close)
        reference = create_signal_provider("spring_hooke_45_-0.5_0.6")
        prior_15m = create_signal_provider("tf15m:spring_hooke_45_-0.5_0.6")
        expected = 0
        observed = set()
        differs_from_15m = False
        bucket: list[Bar] = []
        start_ms = 1_800_000_000_000  # UTC epoch-aligned five-minute boundary.
        for i in range(600):
            price = 1600.0 + 24.0 * math.sin(i / 25.0)
            bar = Bar(
                open_time_ms=start_ms + i * 60_000,
                open=price - 0.5, high=price + 1.0, low=price - 1.0,
                close=price, volume=12.0, close_time_ms=start_ms + (i + 1) * 60_000 - 1,
            )
            now_ms[0] = bar.close_time_ms - 1
            engine._ingest_closed_bars([bar])
            self.assertEqual(engine._telemetry.signal_value, expected)
            self.assertLess(engine._last_bar_open_ms, bar.open_time_ms)

            bucket.append(bar)
            if len(bucket) == 5:
                expected = reference.on_closed_bar(Bar(
                    open_time_ms=bucket[0].open_time_ms, open=bucket[0].open,
                    high=max(b.high for b in bucket), low=min(b.low for b in bucket),
                    close=bucket[-1].close, volume=sum(b.volume for b in bucket),
                    close_time_ms=bucket[-1].close_time_ms,
                ))
                bucket.clear()
            now_ms[0] = bar.close_time_ms
            engine._ingest_closed_bars([bar])
            self.assertEqual(engine._telemetry.signal_value, expected, f"minute {i + 1}")
            self.assertEqual(engine._last_bar_open_ms, bar.open_time_ms)
            observed.add(expected)
            differs_from_15m |= expected != prior_15m.on_closed_bar(bar)

        self.assertEqual(observed, {-1, 0, 1})
        self.assertTrue(differs_from_15m)
        self.assertEqual(exchange.calls, [])

    def test_b206_net_dyn_tp_uses_atr_spacing_and_live_switches_to_fixed(self) -> None:
        exchange = MockBinanceExchange(bid=1590.0, ask=1591.0, mark=1590.5)
        client = BinanceUmClient(
            api_key="test_api_key", api_secret="test_secret_key", transport=exchange.transport,
        )
        ledger = Z1Ledger(self.tmp_dir / "dyn_tp.db")
        self.addCleanup(ledger.close)
        engine = Z1GridEngine(config=Z1BotConfig(), client=client, ledger=ledger)
        self.addCleanup(engine.close)
        engine.warmup()
        engine.start()

        lot_id = ledger.create_buy_lot(
            client_buy_id="Z1B218_B206_E1590_1_BUY", buy_order_id="100", price=1590.0, qty=0.013,
            model_spec="tf5m:spring_hooke_45_-0.5_0.6",
        )
        ledger.mark_buy_filled(lot_id, filled_qty=0.013, avg_price=1590.0, buy_fee_usd=0.005, status="HOLDING")
        snap = engine.tick_once()
        lot = ledger.get_lot(lot_id)
        self.assertEqual(lot["status"], "OPEN_TP")
        tp_dyn = float(lot["tp_price"])
        # Dynamic net_dyn TP is strictly net-profitable (>1590 + fees) and tighter than fixed 1.5% (1614.65)
        self.assertGreater(tp_dyn, 1590.0 * 1.0025)
        self.assertLess(tp_dyn, 1590.0 * 1.013)
        self.assertGreaterEqual(snap["telemetry"]["effective_tp_pct"], 0.20)
        self.assertLessEqual(snap["telemetry"]["effective_tp_pct"], 1.20)

        # Live switch to fixed TP without restart
        res = engine.set_sizing(auto_min_notional=True, min_notional_usdc=20.5, tp_mode="fixed", tp_net_pct=1.8)
        self.assertEqual(res["tp_mode"], "fixed")
        self.assertAlmostEqual(res["effective_tp_pct"], 1.8, places=4)


if __name__ == "__main__":
    unittest.main()
