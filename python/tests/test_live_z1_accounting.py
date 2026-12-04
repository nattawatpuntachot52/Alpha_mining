"""FIFO, persistent performance basis and descriptive order-ID regression tests."""

from decimal import Decimal
from pathlib import Path
import re
import sys
import tempfile
import unittest

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from alpha_mining.live_z1.ledger import Z1Ledger


class FifoAccountingTests(unittest.TestCase):
    def setUp(self):
        self.temp = tempfile.TemporaryDirectory()
        self.path = Path(self.temp.name) / "ledger.db"
        self.ledger = Z1Ledger(self.path)

    def tearDown(self):
        self.ledger.close()
        self.temp.cleanup()

    def fill(self, trade_id, side, qty, price, fee, ts, lot_id=0):
        return self.ledger.record_trade_once(
            trade_id=str(trade_id),
            order_id=str(trade_id),
            side=side,
            qty=qty,
            price=price,
            commission=fee,
            realized_pnl=999,
            trade_time_ms=ts,
            lot_id=lot_id,
        )

    def test_fifo_partial_fees_cashflow_and_idempotency(self):
        self.fill(1, "BUY", 1, 100, 1, 1000)
        self.fill(2, "BUY", 1, 200, 2, 2000)
        self.fill(3, "SELL", 1.5, 300, 3, 3000)
        result = self.ledger.accounting()
        self.assertAlmostEqual(result["realized_cashflow"], 245)
        self.assertAlmostEqual(result["inventory_cost"], 101)
        self.assertEqual(
            [row["status"] for row in result["rows"]], ["CLOSED", "PARTIAL"]
        )
        self.assertEqual([match["qty"] for match in result["matches"]], [1, 0.5])
        self.assertFalse(self.fill(3, "SELL", 1.5, 300, 3, 3000))
        self.ledger.close()
        self.ledger = Z1Ledger(self.path)
        self.assertAlmostEqual(self.ledger.accounting()["realized_cashflow"], 245)
        self.assertAlmostEqual(self.ledger.summary(300)["bot_unrealized_pnl"], 49)

    def test_same_millisecond_sell_does_not_match_future_buy(self):
        self.fill(10, "SELL", 1, 110, 0, 1000)
        self.fill(11, "BUY", 1, 100, 0, 1000)
        result = self.ledger.accounting()
        self.assertEqual(result["realized_cashflow"], 0)
        self.assertEqual(result["unmatched_sell_qty"], 1)
        self.assertEqual(result["open_qty"], 1)

    def test_legacy_order_link_and_uncovered_residual_only(self):
        lot = self.ledger.create_buy_lot(
            client_buy_id="Z1B218_legacy_BUY", buy_order_id="1", price=100, qty=2
        )
        self.ledger.mark_buy_filled(lot, filled_qty=2, avg_price=100, buy_fee_usd=2)
        self.fill(1, "BUY", 1, 100, 1, 0)
        result = self.ledger.accounting()
        self.assertEqual(result["open_qty"], 2)
        self.assertEqual(result["inventory_cost"], 202)
        self.assertEqual(len(result["rows"]), 2)
        self.assertTrue(result["warnings"])

    def test_full_history_fixed_capital_restart_and_fifo_historical_equity(self):
        self.fill(1, "BUY", 1, 100, 1, 1000)
        self.fill(2, "SELL", 0.5, 120, 1, 2000)
        args = dict(max_open_qty=0.2, zone_low=1000, zone_high=2000)
        # Insert retained old snapshots whose stored deltas deliberately use a wrong legacy basis.
        self.ledger._conn.executemany(
            "INSERT INTO equity_snapshots(ts_ms,ts_utc,eth_price,bot_realized_cf,bot_unrealized_pnl,bot_equity_delta,open_qty,pending_buy_qty,inventory_cost_usd,pending_buy_usd,cap_usd) VALUES(?,?,?,0,0,999,0,0,0,0,300)",
            [
                (
                    1000 + i * 1000,
                    f"point-{i}",
                    100 + i,
                )
                for i in range(5001)
            ],
        )
        self.ledger._conn.commit()
        self.ledger.record_equity_snapshot(
            ts_ms=6000000, eth_price=5101, force=True, **args
        )
        result = self.ledger.analytics(current_price=5101, **args)
        series = result["equity_vs_eth_series"]
        self.assertEqual(
            self.ledger._conn.execute(
                "SELECT COUNT(*) FROM equity_snapshots"
            ).fetchone()[0],
            5002,
        )
        self.assertEqual(len(series), 720)
        self.assertEqual(series[0]["eth_price"], 100)
        self.assertEqual(series[-1]["eth_price"], 5101)
        self.assertAlmostEqual(series[0]["bot_ret_pct"], -1 / 750 * 100, places=4)
        self.assertAlmostEqual(
            series[-1]["bot_ret_pct"], (8.5 + 2550.5 - 50.5) / 750 * 100, places=4
        )
        self.ledger.close()
        self.ledger = Z1Ledger(self.path)
        changed = self.ledger.analytics(
            current_price=5101, max_open_qty=1, zone_low=10, zone_high=20
        )
        self.assertEqual(
            result["equity_vs_eth_series"], changed["equity_vs_eth_series"]
        )
        self.assertEqual(changed["capital_base_usd"], 750)
        self.assertEqual(
            changed["performance_baseline"]["benchmark_anchor"]["eth_price"], 100
        )

    def test_descriptive_ids_persist_model_and_tp_recovery_suffix(self):
        model = "tf5m:spring_hooke_45_-0.5_0.6"
        entry = self.ledger.next_client_id(
            "BUY", model_spec=model, price=Decimal("1670.93")
        )
        lot = self.ledger.create_buy_lot(
            client_buy_id=entry,
            buy_order_id="1",
            price=1670.93,
            qty=0.013,
            model_spec=model,
        )
        exit_id = self.ledger.next_client_id(
            f"TP{lot}",
            model_spec=self.ledger.get_lot(lot)["model_spec"],
            price=Decimal("1700.10"),
        )
        self.assertIn("_B206_E1670p93_", entry)
        self.assertIn("_B206_X1700p1_", exit_id)
        self.assertIsNotNone(re.fullmatch(r"[A-Za-z0-9_-]{1,36}", entry))
        self.assertIsNotNone(re.fullmatch(r"[A-Za-z0-9_-]{1,36}", exit_id))
        self.assertEqual(int(re.search(r"_TP(\d+)$", exit_id).group(1)), lot)
        self.assertLessEqual(len(exit_id), 36)
        self.assertLessEqual(len(entry), 36)
        self.assertNotEqual(
            entry,
            self.ledger.next_client_id(
                "BUY", model_spec=model, price=Decimal("1670.93")
            ),
        )
        self.assertIn("_UNK_", self.ledger.next_client_id("TP1", price=Decimal("1700")))
        orphan = self.ledger.next_client_id(
            "BUY", model_spec=model, price=Decimal("1671")
        )
        adopted = self.ledger.adopt_orphan_buy_lot(
            client_buy_id=orphan, buy_order_id="2", price=1671, qty=0.013
        )
        self.assertEqual(self.ledger.get_lot(adopted)["model_spec"], model)


if __name__ == "__main__":
    unittest.main()
