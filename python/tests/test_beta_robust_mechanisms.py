"""Causality, No-Loss-Sell, and Owner-Robust-Beta tests for the 8 new Beta mechanisms."""

from __future__ import annotations

from decimal import Decimal
import math
from pathlib import Path
import sys
import unittest

REPO_ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(REPO_ROOT / "python"))

from alpha_mining.research.backtest_lgb154 import BacktestOptions, run_lgb154_backtest  # noqa: E402
from alpha_mining.research.beta_innovator import generate_novel_beta_batch  # noqa: E402
from alpha_mining.research.beta_store import BetaModelStore  # noqa: E402
from alpha_mining.strategy.lgb154 import (  # noqa: E402
    Bar,
    Lgb154Config,
    RpRange,
    create_signal_provider,
    create_size_provider,
    create_spacing_provider,
    create_tp_policy,
)


def _make_bars(n: int = 3600, *, crash_tail: bool = False) -> list[Bar]:
    bars: list[Bar] = []
    start_ms = 1_760_000_000_000
    px = 2000.0
    for i in range(n):
        wave = 28.0 * math.sin(2.0 * math.pi * i / 180.0) + 10.0 * math.sin(2.0 * math.pi * i / 37.0)
        drift = -0.18 * (i - n // 2) if (crash_tail and i > n // 2) else 0.0
        nxt = max(600.0, 2000.0 + wave + drift)
        hi = max(px, nxt) + 4.5
        lo = min(px, nxt) - 4.5
        vol = 120.0 + 40.0 * abs(math.sin(i / 15.0))
        bars.append(
            Bar(
                open_time_ms=start_ms + i * 60_000,
                open=px,
                high=hi,
                low=lo,
                close=nxt,
                volume=vol,
            )
        )
        px = nxt
    return bars


class TestBetaRobustMechanisms(unittest.TestCase):
    def test_new_signals_and_spacings_are_strictly_causal(self) -> None:
        bars = _make_bars(400)
        mutated = list(bars[:220]) + [
            Bar(b.open_time_ms, b.open * 3.0, b.high * 3.2, b.low * 2.8, b.close * 3.1, b.volume * 9.0)
            for b in bars[220:]
        ]

        for sig_spec in (
            "tf5m:choppiness_grid_20_50",
            "tf5m:hurst_vr_4_48_1.15",
            "tf5m:amihud_abs_30_0.35",
            "tf5m:mtf_brake_8_24_6",
        ):
            p1 = create_signal_provider(sig_spec)
            p2 = create_signal_provider(sig_spec)
            out1 = [p1.on_closed_bar(b) for b in bars[:220]]
            out2 = [p2.on_closed_bar(b) for b in mutated[:220]]
            self.assertEqual(out1, out2, f"causality violation in {sig_spec}")

        for sp_spec in (
            "asym_vol_60_2.8_5.5_0.2_1.6",
            "inv_convex_0.2_2.8_4.0_0.2_1.8",
        ):
            s1 = create_spacing_provider(sp_spec)
            s2 = create_spacing_provider(sp_spec)
            v1, v2 = [], []
            for b in bars[:220]:
                s1.on_closed_bar(b)
                v1.append(s1.current_spacing_pct(0.4))
            for b in mutated[:220]:
                s2.on_closed_bar(b)
                v2.append(s2.current_spacing_pct(0.4))
            self.assertEqual(v1, v2, f"causality violation in {sp_spec}")
            self.assertGreaterEqual(min(v1), 0.2 - 1e-9)
            self.assertLessEqual(max(v1), 1.8 + 1e-9)

    def test_time_decay_tp_never_sells_below_entry_and_throttled_size_respects_bounds(self) -> None:
        tp = create_tp_policy("net_decay_1.2_0.25_24")
        self.assertAlmostEqual(tp.target_net_pct(0.5, 0.0, hold_hours=0.0), 1.2, places=6)
        self.assertAlmostEqual(tp.target_net_pct(0.5, 0.0, hold_hours=24.0), 0.725, places=6)
        # Even after 10,000 hours, floor stays strictly profitable (>= 0.25% NET after fees+funding)
        self.assertGreaterEqual(tp.target_net_pct(0.5, 0.9, hold_hours=10_000.0), 0.25)

        sz = create_size_provider("size_usddd_60_0.01_0.05_1.5")
        q_low_inv = sz.compute_order_qty(level_price=1500.0, zone_high=5000.0, zone_low=500.0, inventory_ratio=0.0)
        q_high_inv = sz.compute_order_qty(level_price=1500.0, zone_high=5000.0, zone_low=500.0, inventory_ratio=0.9)
        self.assertGreater(q_low_inv, q_high_inv)
        self.assertGreaterEqual(q_high_inv, 0.01)
        self.assertLessEqual(q_low_inv, 0.05)

        # End-to-end 1m backtest with all new mechanisms -> ZERO loss trades (100% win rate)
        bars = _make_bars(4000, crash_tail=False)
        cfg = Lgb154Config(
            high=Decimal("3000"),
            low=Decimal("1000"),
            spacing_pct=Decimal("0.4"),
            order_quantity=Decimal("0.02"),
            max_entry_order_quantity=Decimal("0.05"),
            max_entry_order_notional_usdt=Decimal("200"),
            max_position_quantity=Decimal("2.0"),
            max_notional_usdt=Decimal("10000"),
            rp_ranges=(RpRange(from_grid=0, to_grid=500, rp_id="rp1", max_quantity=Decimal("2.0"), max_notional_usdt=Decimal("10000")),),
        )
        res = run_lgb154_backtest(
            bars,
            cfg,
            signal_provider=create_signal_provider("tf5m:choppiness_grid_20_50"),
            spacing_provider=create_spacing_provider("asym_vol_60_2.8_5.5_0.2_1.6"),
            tp_policy=tp,
            size_provider=sz,
            options=BacktestOptions(initial_capital=Decimal("10000"), record_trades=True),
        )
        self.assertGreater(res.closed_trades_count, 0)
        self.assertEqual(res.win_rate_pct, 100.0)
        self.assertGreater(res.total_volume_eth, 0.0)
        self.assertTrue(len(res.trades) > 0)
        self.assertTrue(all(t.net_pnl > 0.0 and t.exit_price > t.avg_entry_price for t in res.trades))

    def test_owner_robust_gates_block_loss_sells_and_tail_spikes(self) -> None:
        reasons_loss = BetaModelStore.evaluate_hard_gates(
            {
                "would_liquidate": False,
                "max_drawdown_pct": 15.0,
                "mtm_pnl_usd": 500.0,
                "cashflow_net_usd": 1200.0,
                "active_trading_pct": 90.0,
                "weekly_count": 100,
                "closed_trades_count": 500,
                "win_rate_pct": 95.0,
                "weekly_top5_tail_pct": 15.0,
            },
            require_no_loss_sell=True,
            max_top5_tail_pct=45.0,
        )
        self.assertIn("SOLD_BELOW_ENTRY", reasons_loss)

        reasons_tail = BetaModelStore.evaluate_hard_gates(
            {
                "would_liquidate": False,
                "max_drawdown_pct": 15.0,
                "mtm_pnl_usd": 500.0,
                "cashflow_net_usd": 2900.0,
                "active_trading_pct": 85.0,
                "weekly_count": 100,
                "closed_trades_count": 500,
                "win_rate_pct": 100.0,
                "weekly_top5_tail_pct": 92.3,
            },
            require_no_loss_sell=True,
            max_top5_tail_pct=45.0,
        )
        self.assertIn("TAIL_CONCENTRATION_EXCEEDS_45PCT", reasons_tail)

    def test_robust_beta_ranking_and_innovator_emit_new_mechanisms(self) -> None:
        store = BetaModelStore(REPO_ROOT / "beta_mining")
        board = store.compute_ranking(rank_by="robust_beta", write_file=False)
        self.assertGreater(len(board["top_ranked"]), 0)
        top1 = board["top_ranked"][0]
        # Top robust Beta model must have high activity, 100% no-loss-sell, and low tail concentration.
        # On the full 2020-01-01..2026-11-30 epoch, ~13% of weeks (Jan-Nov 2020) sit below zone_low=$500,
        # capping theoretical activity at ~87%, so >=80% represents >92% activity across all in-zone weeks.
        self.assertGreaterEqual(float(top1["active_trading_pct"]), 80.0)
        self.assertGreaterEqual(float(top1["win_rate_pct"]), 99.5)
        self.assertLessEqual(float(top1["weekly_top5_tail_pct"]), 20.0)

        batch = generate_novel_beta_batch(store, 12, use_surrogate=True)
        self.assertEqual(len(batch), 12)
        specs = [x["signal_spec"] for x in batch]
        # Brand-new families should get exploration bonus and appear immediately in next unmined batch
        self.assertTrue(
            any(
                tok in s
                for s in specs
                for tok in ("choppiness_grid", "hurst_vr", "amihud_abs", "mtf_brake", "asym_vol", "inv_convex", "net_decay", "size_usddd")
            )
        )


if __name__ == "__main__":
    unittest.main()
