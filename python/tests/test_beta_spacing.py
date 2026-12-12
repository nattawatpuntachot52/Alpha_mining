"""Unit and invariant tests for the 5 Beta Mining SpacingProvider families and NET Dynamic TP."""

from __future__ import annotations

from dataclasses import replace
from decimal import Decimal
import math
import sys
import tempfile
import unittest
from pathlib import Path

REPO_ROOT = Path(__file__).resolve().parents[2]
PYTHON_SRC = REPO_ROOT / "python"
if str(PYTHON_SRC) not in sys.path:
    sys.path.insert(0, str(PYTHON_SRC))

from alpha_mining.research.backtest_lgb154 import (  # noqa: E402
    BacktestOptions,
    run_lgb154_backtest,
)
from alpha_mining.research.beta_store import BetaModelStore  # noqa: E402
from alpha_mining.strategy.lgb154 import (  # noqa: E402
    Bar,
    DepthProgressiveSize,
    Lgb154Config,
    RpRange,
    build_grid_levels,
    create_signal_provider,
    create_size_provider,
    create_spacing_provider,
    create_tp_policy,
    parse_beta_model_spec,
    parse_beta_model_spec_full,
)


def _synth_crash_rebound_bars(n: int = 900) -> list[Bar]:
    """Generate deterministic 1m OHLCV bars featuring calm oscillation, steep crash, and recovery."""
    bars: list[Bar] = []
    t0 = 1_760_000_000_000
    price = 3200.0
    for i in range(n):
        if i < 250:
            drift = 18.0 * math.sin(2.0 * math.pi * i / 28.0)
            target = 3200.0 + drift
            wick = 5.0
        elif i < 550:
            # Steep waterfall crash from 3200 -> 2150 with volatile wicks
            prog = (i - 250) / 300.0
            target = 3200.0 - 1050.0 * prog + 35.0 * math.sin(2.0 * math.pi * i / 19.0)
            wick = 18.0
        else:
            # Recovery & range oscillation 2150 -> 2850
            prog = (i - 550) / max(1, n - 550)
            target = 2150.0 + 700.0 * prog + 30.0 * math.sin(2.0 * math.pi * i / 24.0)
            wick = 9.0
        hi = max(price, target) + wick
        lo = max(100.0, min(price, target) - wick)
        bars.append(Bar(open_time_ms=t0 + i * 60_000, open=price, high=hi, low=lo, close=target, volume=100.0))
        price = target
    return bars


def _cfg_2eth() -> Lgb154Config:
    base = Lgb154Config.ethusdt_usdm_default()
    levels = build_grid_levels(Decimal("5000"), Decimal("500"), Decimal("0.20"), base.tick_size)
    return replace(
        base,
        high=Decimal("5000"),
        low=Decimal("500"),
        spacing_pct=Decimal("0.20"),
        order_quantity=Decimal("0.05"),
        max_entry_order_quantity=Decimal("0.05"),
        max_entry_order_notional_usdt=Decimal("500"),
        max_position_quantity=Decimal("2.0"),
        max_notional_usdt=Decimal("10000"),
        rp_ranges=(
            RpRange(
                from_grid=0,
                to_grid=levels[-1][0],
                rp_id="RP001",
                max_quantity=Decimal("2.0"),
                max_notional_usdt=Decimal("10000"),
            ),
        ),
    )


class TestSpacingFamiliesAndDynamicTp(unittest.TestCase):
    def test_all_five_spacing_families_parse_and_respect_bounds(self) -> None:
        specs = [
            ("fixed_0.45", "fixed_pct", False),
            ("atr_60_3.5", "atr_range", True),
            ("parkinson_60_4.0", "atr_range", True),
            ("logret_90_4.2", "log_return_vol", True),
            ("ewma_logret_45_4.0_1.6", "ewma_asymmetric", True),
            ("inv_step_0.20_3.0_2.2", "inventory_hybrid", True),
        ]
        bars = _synth_crash_rebound_bars(200)
        for spec_str, expected_mode, expected_dyn in specs:
            prov = create_spacing_provider(spec_str)
            self.assertEqual(prov.mode, expected_mode)
            self.assertEqual(prov.is_dynamic, expected_dyn)
            for b in bars:
                prov.on_closed_bar(b)
                s0 = prov.current_spacing_pct(0.0)
                s1 = prov.current_spacing_pct(1.0)
                self.assertGreaterEqual(s0, prov.min_spacing_pct - 1e-9)
                self.assertLessEqual(s0, prov.max_spacing_pct + 1e-9)
                self.assertGreaterEqual(s1, prov.min_spacing_pct - 1e-9)
                self.assertLessEqual(s1, prov.max_spacing_pct + 1e-9)
                if expected_mode == "inventory_hybrid":
                    self.assertGreaterEqual(s1, s0)

    def test_zero_lookahead_and_strict_2eth_cap_and_100pct_net_tp_winrate(self) -> None:
        bars = _synth_crash_rebound_bars(900)
        cfg = _cfg_2eth()
        opt = BacktestOptions(
            initial_capital=Decimal("10000"),
            fill_mode="strict_cross",
            default_funding_rate_8h=0.0005,  # Heavy +5 bps per 8h funding penalty on longs!
            use_funding=True,
            record_trades=True,
        )

        five_models = [
            "ha_1m@fixed_0.45",
            "ha_1m@parkinson_60_4.0",
            "ha_1m@logret_90_4.2",
            "ha_1m@ewma_logret_45_4.0_1.6",
            "ha_1m@inv_step_0.20_3.0_2.2",
        ]
        for raw in five_models:
            sig_s, sp_s, tp_s = parse_beta_model_spec(raw)
            res = run_lgb154_backtest(
                bars,
                cfg,
                signal_provider=create_signal_provider(sig_s),
                spacing_provider=create_spacing_provider(sp_s),
                tp_policy=create_tp_policy(tp_s),
                options=opt,
            )
            # 1. Strict 2.0 ETH cap never exceeded
            self.assertLessEqual(res.max_open_qty, 2.0 + 1e-9, f"{raw} exceeded 2.0 ETH cap")
            # 2. Accounting conservation: total MTM PnL == realized_net + unrealized_end + funding_on_open
            # Note: ending_equity = initial_capital + realized_net + open_funding_total + raw_open_mtm
            self.assertAlmostEqual(
                res.ending_equity - res.initial_capital,
                res.total_mtm_pnl,
                places=4,
            )
            # 3. Every closed cycle under NET Dynamic TP is strictly net-positive after fees AND heavy funding!
            self.assertGreater(res.closed_trades_count, 0, f"{raw} should close cycles")
            for tr in res.trades:
                self.assertGreater(tr.net_pnl, 0.0, f"{raw} closed a losing trade under NET Dynamic TP: {tr}")
            self.assertEqual(res.win_rate_pct, 100.0)
            self.assertEqual(res.profit_factor, 999.0)

        # 4. Zero-lookahead causal check: mutating bars[450:] must leave prefix run bars[:450] identical!
        mutated = list(bars)
        for j in range(450, len(mutated)):
            b = mutated[j]
            mutated[j] = Bar(b.open_time_ms, b.open * 0.5, b.high * 0.5, b.low * 0.5, b.close * 0.5, b.volume)

        r_prefix_orig = run_lgb154_backtest(
            bars[:450],
            cfg,
            signal_provider=create_signal_provider("ha_1m"),
            spacing_provider=create_spacing_provider("logret_90_4.2"),
            tp_policy=create_tp_policy("net_dyn"),
            options=opt,
        )
        r_prefix_mut = run_lgb154_backtest(
            mutated[:450],
            cfg,
            signal_provider=create_signal_provider("ha_1m"),
            spacing_provider=create_spacing_provider("logret_90_4.2"),
            tp_policy=create_tp_policy("net_dyn"),
            options=opt,
        )
        self.assertEqual(r_prefix_orig.realized_net_pnl, r_prefix_mut.realized_net_pnl)
        self.assertEqual(r_prefix_orig.buy_fills, r_prefix_mut.buy_fills)

    def test_consistent_profit_ranking_requires_positive_mtm(self) -> None:
        bars = _synth_crash_rebound_bars(400)
        cfg = _cfg_2eth()
        opt = BacktestOptions(initial_capital=Decimal("10000"))
        with tempfile.TemporaryDirectory() as tmp:
            store = BetaModelStore(Path(tmp) / "store")
            r_pos = run_lgb154_backtest(
                bars,
                cfg,
                signal_provider=create_signal_provider("ha_1m"),
                spacing_provider=create_spacing_provider("fixed_0.45"),
                tp_policy=create_tp_policy("net_dyn"),
                options=opt,
            )
            r_neg = replace(r_pos, total_mtm_pnl=-500.0, total_mtm_return_pct=-5.0, realized_net_pnl=4000.0)
            store.record_model_run(model_id="beta_001_neg_mtm", batch_date="2026-11-26", signal_spec="ha_1m", result=r_neg)
            store.record_model_run(
                model_id="beta_002_pos_mtm", batch_date="2026-11-26", signal_spec="ha_1m@fixed_0.45", result=r_pos
            )
            if r_pos.total_mtm_pnl > 0:
                board = store.compute_ranking(rank_by="consistent_profit", write_file=False)
                self.assertEqual([x["model_id"] for x in board["top_ranked"]], ["beta_002_pos_mtm"])
                self.assertIn("NEGATIVE_OR_ZERO_MTM_PNL", board["disqualified"][0]["disqualify_reasons"])

    def test_progressive_size_round_trips_full_price_depth(self) -> None:
        high = Bar(open_time_ms=0, open=4000, high=4000, low=4000, close=4000, volume=1)
        cases = (("", 1.15, 35), ("_1.3", 1.3, 35), ("_1.15_35", 1.15, 35), ("_1.15_50", 1.15, 50))
        for base in (0.01, 0.015):
            for suffix, power, depth in cases:
                spec = f"size_prog_{base}_0.03{suffix}"
                with self.subTest(size=spec):
                    raw = f"pure_grid@fixed_1.0@net_fixed_1.5@{spec}"
                    create_signal_provider(raw)
                    provider = create_size_provider(parse_beta_model_spec_full(raw)[3])
                    self.assertIsInstance(provider, DepthProgressiveSize)
                    self.assertEqual(provider.name, spec)
                    self.assertEqual(provider.lookback_bars, 43_200)
                    self.assertEqual((provider.power, provider.full_dd_pct), (power, depth))
                    provider.on_closed_bar(high)
                    # A 35% price decline saturates the legacy curve and only partly fills the 50% curve.
                    qty = provider.compute_order_qty(level_price=2600, zone_high=5000, zone_low=500)
                    self.assertAlmostEqual(qty, base + (0.03 - base) * (35 / depth) ** power)
                    self.assertAlmostEqual(
                        provider.compute_order_qty(level_price=2000, zone_high=5000, zone_low=500), 0.03
                    )

    def test_progressive_size_rejects_invalid_depth_and_power(self) -> None:
        for suffix in ("1.15_nan", "1.15_inf", "1.15_1", "1.15_-5", "nan_50", "inf_50", "0_50", "1.15_50_35"):
            with self.subTest(suffix=suffix), self.assertRaises(ValueError):
                create_size_provider(f"size_prog_0.01_0.03_{suffix}")

    def test_pure_grid_1pct_tp_2_to_5pct_and_all_size_providers_causal_and_capped(self) -> None:
        bars = _synth_crash_rebound_bars(900)
        cfg = _cfg_2eth()
        opt = BacktestOptions(
            initial_capital=Decimal("10000"),
            fill_mode="strict_cross",
            default_funding_rate_8h=0.0004,
            use_funding=True,
            record_trades=True,
        )

        size_specs = [
            ("size_fixed_0.03", "fixed_qty", False),
            ("size_usd_85", "constant_usd", True),
            ("size_prog_0.015_0.055", "depth_progressive", True),
            ("size_invvol_0.03_60_0.10", "inverse_vol", True),
            ("size_eqpct_0.85", "equity_pct", True),
        ]
        for sz_raw, expected_mode, expected_dyn in size_specs:
            sz = create_size_provider(sz_raw)
            self.assertEqual(sz.mode, expected_mode)
            self.assertEqual(sz.is_dynamic, expected_dyn)
            for b in bars[:120]:
                sz.on_closed_bar(b)
            q_hi = sz.compute_order_qty(level_price=3500.0, zone_high=5000.0, zone_low=500.0, inventory_ratio=0.0)
            q_lo = sz.compute_order_qty(level_price=2000.0, zone_high=5000.0, zone_low=500.0, inventory_ratio=0.8)
            self.assertGreaterEqual(q_hi, sz.min_order_qty - 1e-9)
            self.assertLessEqual(q_hi, sz.max_order_qty + 1e-9)
            self.assertGreaterEqual(q_lo, sz.min_order_qty - 1e-9)
            self.assertLessEqual(q_lo, sz.max_order_qty + 1e-9)
            if expected_mode in {"constant_usd", "depth_progressive"}:
                self.assertGreater(q_lo, q_hi)

        matrix_specs = [
            "pure_grid@fixed_1.0@net_fixed_2.0@size_fixed_0.03",
            "pure_grid@fixed_1.0@net_fixed_3.0@size_usd_85",
            "pure_grid@fixed_1.0@net_fixed_4.0@size_prog_0.015_0.055",
            "pure_grid@fixed_1.0@net_fixed_4.0@size_prog_0.015_0.03_1.15_50",
            "pure_grid@fixed_1.0@net_fixed_5.0@size_invvol_0.03_60_0.10",
            "rsi_trend_28_50_50@fixed_1.0@net_fixed_2.0@size_eqpct_0.85",
        ]
        for raw in matrix_specs:
            sig_s, sp_s, tp_s, sz_s = parse_beta_model_spec_full(raw)
            res = run_lgb154_backtest(
                bars,
                cfg,
                signal_provider=create_signal_provider(sig_s),
                spacing_provider=create_spacing_provider(sp_s),
                tp_policy=create_tp_policy(tp_s),
                size_provider=create_size_provider(sz_s),
                options=opt,
            )
            self.assertEqual(res.size_spec, sz_s)
            self.assertLessEqual(res.max_open_qty, 2.0 + 1e-9, f"{raw} breached 2.0 ETH cap")
            for tr in res.trades:
                self.assertGreater(tr.net_pnl, 0.0, f"{raw} closed non-positive cycle: {tr}")
                # No same-bar buy+sell roundtrip allowed
                self.assertGreater(tr.exit_time_ms, tr.entry_time_ms)
            if res.closed_trades_count > 0:
                self.assertEqual(res.win_rate_pct, 100.0)

        # Prefix causality proof for PureGrid + DepthProgressiveSize & InverseVolSize
        mutated = list(bars)
        for j in range(450, len(mutated)):
            b = mutated[j]
            mutated[j] = Bar(b.open_time_ms, b.open * 0.4, b.high * 0.4, b.low * 0.4, b.close * 0.4, b.volume)
        for dyn_sz in ("size_prog_0.015_0.055", "size_invvol_0.03_60_0.10"):
            r1 = run_lgb154_backtest(
                bars[:450],
                cfg,
                signal_provider=create_signal_provider("pure_grid"),
                spacing_provider=create_spacing_provider("fixed_1.0"),
                tp_policy=create_tp_policy("net_fixed_2.0"),
                size_provider=create_size_provider(dyn_sz),
                options=opt,
            )
            r2 = run_lgb154_backtest(
                mutated[:450],
                cfg,
                signal_provider=create_signal_provider("pure_grid"),
                spacing_provider=create_spacing_provider("fixed_1.0"),
                tp_policy=create_tp_policy("net_fixed_2.0"),
                size_provider=create_size_provider(dyn_sz),
                options=opt,
            )
            self.assertEqual(r1.realized_net_pnl, r2.realized_net_pnl)
            self.assertEqual(r1.buy_fills, r2.buy_fills)
            self.assertEqual(r1.buy_volume_eth, r2.buy_volume_eth)

    def test_novel_beta_signals_autonomous_innovator_and_strict_2eth_guard(self) -> None:
        from alpha_mining.research.beta_innovator import generate_novel_beta_batch
        import subprocess as sp_mod

        bars = _synth_crash_rebound_bars(320)
        cfg = _cfg_2eth()
        opt = BacktestOptions(initial_capital=Decimal("10000"), fill_mode="strict_cross", record_trades=True)
        for sig_name in (
            "kalman_er_30_0.55",
            "vwap_z_60_-0.6_0.4",
            "sweep_rev_30",
            "spring_hooke_45_-0.5_0.6",
            "reynolds_lam_30_0.45",
            "kinematic_brake_20_0.25",
        ):
            r_full = run_lgb154_backtest(
                bars,
                cfg,
                signal_provider=create_signal_provider(sig_name),
                spacing_provider=create_spacing_provider("fixed_0.50"),
                tp_policy=create_tp_policy("net_fixed_1.5"),
                size_provider=create_size_provider("size_usd_85"),
                options=opt,
            )
            self.assertLessEqual(r_full.max_open_qty, 2.0 + 1e-9)

        with tempfile.TemporaryDirectory() as tmp:
            store = BetaModelStore(Path(tmp) / "beta_store")
            b1 = generate_novel_beta_batch(store, 10)
            self.assertEqual(len(b1), 10)
            specs1 = {m["signal_spec"] for m in b1}
            self.assertEqual(len(specs1), 10)
            sig_families = set()
            sp_specs = set()
            for s in specs1:
                sig_part, sp_part, _tp_part, sz_part = s.split("@")
                self.assertTrue(sig_part.startswith(("tf5m:", "tf15m:", "tf30m:")))
                inner = sig_part.split(":", 1)[1]
                toks = inner.split("_")
                fam_key = "_".join(toks[:2]) if toks[0] == "rsi" else toks[0]
                sig_families.add(fam_key)
                sp_specs.add(sp_part)
                self.assertGreaterEqual(create_spacing_provider(sp_part).min_spacing_pct, 0.1 - 1e-12)
                sz_p = create_size_provider(sz_part)
                self.assertGreaterEqual(sz_p.min_order_qty, 0.01 - 1e-12)
                self.assertLessEqual(sz_p.max_order_qty, 0.05 + 1e-12)
            # Confirm genuine per-round diversity (10 distinct signal families + 10 distinct 1-digit spacings)
            self.assertEqual(len(sig_families), 10)
            self.assertEqual(len(sp_specs), 10)
            self.assertEqual({s.split("@")[0].split(":", 1)[0] for s in specs1}, {"tf5m", "tf15m", "tf30m"})
            self.assertTrue(any("size_usd_" in s or "size_prog_" in s for s in specs1))
            self.assertTrue(any("size_fixed_" in s for s in specs1))
            b2 = generate_novel_beta_batch(store, 10, exclude_specs=specs1)
            self.assertTrue(specs1.isdisjoint({m["signal_spec"] for m in b2}))

            # Verify CLI strictly rejects --max-position-qty > 2.0 ETH
            bad = sp_mod.run(
                [
                    sys.executable,
                    str(REPO_ROOT / "scripts" / "beta_mining.py"),
                    "--store-dir",
                    str(Path(tmp) / "beta_store"),
                    "run-daily",
                    "--max-position-qty",
                    "2.5",
                ],
                capture_output=True,
                text=True,
                check=False,
            )
            self.assertNotEqual(bad.returncode, 0)
            self.assertIn("2.0 ETH", bad.stderr)

    def test_beta_timeframe_signal_adapter_strictly_5m_15m_30m_and_causal(self) -> None:
        # Allowed signal TFs are strictly >1m and <1h: 5m, 15m, 30m
        for disallowed in ("tf1m:ema_9_21", "tf1h:ema_9_21", "tf4h:ha", "tf1d:supertrend"):
            with self.assertRaises(ValueError):
                create_signal_provider(disallowed)

        # UTC epoch aligned 1m bars starting on exact 30m boundary
        t0 = 1_760_000_400_000  # divisible by 1_800_000
        bars_a = [
            Bar(
                open_time_ms=t0 + i * 60_000,
                open=3000.0 + 40.0 * math.sin(i / 8.0),
                high=3010.0 + 40.0 * math.sin(i / 8.0),
                low=2990.0 + 40.0 * math.sin(i / 8.0),
                close=3002.0 + 40.0 * math.sin(i / 8.0),
                volume=100.0,
            )
            for i in range(240)
        ]
        # Corrupt future bars after index 185 to prove zero lookahead on prefix [:185]
        bars_b = list(bars_a[:185]) + [
            Bar(
                open_time_ms=b.open_time_ms,
                open=9000.0,
                high=9050.0,
                low=8950.0,
                close=9010.0,
                volume=9999.0,
            )
            for b in bars_a[185:]
        ]
        for sig_spec in ("tf5m:ema_3_6", "tf15m:ha", "tf30m:spring_hooke_5_-0.5_0.6"):
            pa = create_signal_provider(sig_spec)
            pb = create_signal_provider(sig_spec)
            seq_a = [pa.on_closed_bar(b) for b in bars_a[:185]]
            seq_b = [pb.on_closed_bar(b) for b in bars_b[:185]]
            self.assertEqual(seq_a, seq_b, f"lookahead detected in {sig_spec}")

        # Verify 5m signal only transitions at exact 5m closes (i % 5 == 4)
        p5 = create_signal_provider("tf5m:ema_3_6")
        sigs = [p5.on_closed_bar(b) for b in bars_a]
        for i in range(1, len(sigs)):
            if i % 5 != 4:
                self.assertEqual(sigs[i], sigs[i - 1], f"5m signal mutated intra-bar at minute idx={i}")

        cfg = _cfg_2eth()
        opt = BacktestOptions(initial_capital=Decimal("10000"), fill_mode="strict_cross", record_trades=False)
        for tf_sig in (
            "tf5m:ha",
            "tf15m:spring_hooke_45_-0.5_0.6",
            "tf30m:reynolds_lam_30_0.45",
            "tf5m:thermo_grid_36_6_0.82",
            "tf15m:asym_skew_32_0.25",
            "tf30m:squeeze_pulse_20_2.0_1.5",
            "tf15m:hawkes_flow_24_0.85_1.4",
        ):
            res = run_lgb154_backtest(
                _synth_crash_rebound_bars(360),
                cfg,
                signal_provider=create_signal_provider(tf_sig),
                spacing_provider=create_spacing_provider("fixed_0.1"),
                tp_policy=create_tp_policy("net_fixed_0.4"),
                size_provider=create_size_provider("size_usd_45_0.01_0.05"),
                options=opt,
            )
            self.assertLessEqual(res.max_open_qty, 2.0 + 1e-9)
            self.assertEqual(res.signal_name, tf_sig)

        # Verify causal prefix-invariance for all 4 new innovation signal families
        for innov_sig in (
            "tf5m:thermo_grid_12_5_0.82",
            "tf15m:asym_skew_8_0.25",
            "tf5m:squeeze_pulse_6_2.0_1.5",
            "tf15m:hawkes_flow_6_0.85_1.4",
        ):
            pa = create_signal_provider(innov_sig)
            pb = create_signal_provider(innov_sig)
            self.assertEqual([pa.on_closed_bar(b) for b in bars_a[:185]], [pb.on_closed_bar(b) for b in bars_b[:185]])

    def test_beta_70pct_active_trading_gate_and_honest_trial_counter(self) -> None:
        from dataclasses import replace as dc_replace
        import tempfile
        from alpha_mining.research.beta_store import BetaModelStore

        cfg = _cfg_2eth()
        opt = BacktestOptions(initial_capital=Decimal("10000"), fill_mode="strict_cross", record_trades=False)
        base_res = run_lgb154_backtest(
            _synth_crash_rebound_bars(320),
            cfg,
            signal_provider=create_signal_provider("pure_grid"),
            spacing_provider=create_spacing_provider("fixed_0.5"),
            tp_policy=create_tp_policy("net_fixed_1.5"),
            options=opt,
        )
        self.assertGreaterEqual(base_res.active_trading_pct, 0.0)

        with tempfile.TemporaryDirectory() as td:
            store = BetaModelStore(Path(td))
            store.ensure_initialized()
            high_act = dc_replace(base_res, weekly_count=100, active_trading_pct=82.5, weekly_positive_cf_pct=80.0, max_drawdown_pct=15.0, realized_net_pnl=500.0, total_mtm_pnl=400.0, would_liquidate=False)
            low_act = dc_replace(base_res, weekly_count=100, active_trading_pct=45.0, weekly_positive_cf_pct=45.0, max_drawdown_pct=10.0, realized_net_pnl=900.0, total_mtm_pnl=800.0, would_liquidate=False)
            store.record_model_run(model_id="beta_001_active", batch_date="2026-12-02", signal_spec="pure_grid@fixed_0.5@net_fixed_1.5", result=high_act)
            store.record_model_run(model_id="beta_002_idle", batch_date="2026-12-02", signal_spec="pure_grid@fixed_1.0@net_fixed_1.5", result=low_act)

            board = store.compute_ranking(rank_by="cashflow_dd", write_file=False)
            top_ids = [r["model_id"] for r in board["top_ranked"]]
            disq = {r["model_id"]: r["disqualify_reasons"] for r in board["disqualified"]}
            self.assertEqual(top_ids, ["beta_001_active"])
            self.assertIn("beta_002_idle", disq)
            self.assertIn("ACTIVE_TRADING_BELOW_70PCT", disq["beta_002_idle"])
            self.assertEqual(board["ranking_rule"]["hard_gates"]["min_active_trading_pct"], 70.0)

            before_trials = int(store.load_catalog()["total_trials"])
            after_trials = store.increment_trials(3)
            self.assertEqual(after_trials, before_trials + 3)


if __name__ == "__main__":
    unittest.main()
