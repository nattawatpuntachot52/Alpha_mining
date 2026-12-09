"""Unit, causality, anti-overfit, and innovator integration tests for Symbolic GP Formula Discovery."""

from __future__ import annotations

import math
import random
import re
import sys
import tempfile
import unittest
from pathlib import Path

REPO_ROOT = Path(__file__).resolve().parents[2]
PYTHON_SRC = REPO_ROOT / "python"
if str(PYTHON_SRC) not in sys.path:
    sys.path.insert(0, str(PYTHON_SRC))

from alpha_mining.ml.surrogate_search import extract_alpha_features, extract_beta_features  # noqa: E402
from alpha_mining.ml.symbolic_gp import (  # noqa: E402
    MAX_TREE_DEPTH,
    MAX_TREE_NODES,
    SEED_GP_DNAS_NO_FUNDING,
    SEED_GP_DNAS_WITH_FUNDING,
    GpNode,
    SymbolicGpError,
    align_causal_funding_to_bars,
    canonicalize_tree,
    crossover_trees,
    evaluate_gp_series,
    evolve_gp_formulas,
    format_gp_formula,
    is_nontrivial_tree,
    mutate_tree,
    parse_gp_dna,
    parsimony_penalty,
    random_gp_tree,
)
from alpha_mining.research.alpha_innovator import generate_novel_alpha_specs  # noqa: E402
from alpha_mining.research.alpha_signals import Series, TIMEFRAME_MS, build_positions  # noqa: E402
from alpha_mining.research.alpha_store import AlphaModelStore  # noqa: E402
from alpha_mining.research.backtest_lgb154 import run_lgb154_backtest  # noqa: E402
from alpha_mining.research.beta_innovator import generate_novel_beta_batch  # noqa: E402
from alpha_mining.research.beta_store import BetaModelStore  # noqa: E402
from alpha_mining.research.model_library import _describe_alpha_details, _describe_beta_details  # noqa: E402
from alpha_mining.research.portal_hub import humanize_alpha_model, humanize_beta_signal  # noqa: E402
from alpha_mining.strategy.lgb154 import Bar, Lgb154Config, create_signal_provider  # noqa: E402

_SAFE_DNA_RE = re.compile(r"^[a-z0-9_]+(-[a-z0-9_]+)*$")


def _make_bars_and_funding(n: int = 360, step_ms: int = 900_000) -> tuple[list[Bar], dict[int, float]]:
    t0 = 1_704_067_200_000  # 2024-01-01T00:00:00Z
    bars: list[Bar] = []
    funding: dict[int, float] = {}
    px = 2400.0
    for i in range(n):
        ts = t0 + i * step_ms
        close_ts = ts + step_ms - 1
        drift = -3.5 if (120 <= i <= 185) else (1.8 if i < 120 else 0.9)
        nxt = max(600.0, px + drift + 16.0 * math.sin(i / 5.0) + 9.0 * math.cos(i / 11.0))
        upper_spike = 22.0 if (115 <= i <= 135) else 5.0
        lower_spike = 20.0 if (180 <= i <= 195) else 5.0
        hi = max(px, nxt) + upper_spike
        lo = max(500.0, min(px, nxt) - lower_spike)
        vol = 100.0 + (260.0 if (118 <= i <= 150) else 35.0 * abs(math.sin(i / 3.0)))
        bars.append(Bar(open_time_ms=ts, open=px, high=hi, low=lo, close=nxt, volume=vol, close_time_ms=close_ts))
        if i % 8 == 0:
            # Crowded positive funding ahead of the simulated drop, negative after capitulation
            funding[close_ts] = 0.00065 if (80 <= i <= 130) else (-0.00025 if i > 175 else 0.00010)
        px = nxt
    return bars, funding


class TestSymbolicGpFormulaDiscovery(unittest.TestCase):
    def test_dna_roundtrip_canonicalization_and_complexity_bounds(self) -> None:
        rng = random.Random(42)
        for seed_dna in (*SEED_GP_DNAS_WITH_FUNDING, *SEED_GP_DNAS_NO_FUNDING):
            node = canonicalize_tree(parse_gp_dna(seed_dna))
            dna = node.to_dna()
            self.assertRegex(dna, _SAFE_DNA_RE)
            self.assertLessEqual(node.depth, MAX_TREE_DEPTH)
            self.assertLessEqual(node.node_count, MAX_TREE_NODES)
            self.assertTrue(is_nontrivial_tree(node))
            self.assertEqual(parse_gp_dna(dna), node)
            self.assertTrue(format_gp_formula(node, compact=False))
            self.assertTrue(format_gp_formula(node, compact=True))

        # Generate, cross over, and mutate 80 trees — every single one must obey anti-overfit caps
        trees = [random_gp_tree(rng, allow_funding=True) for _ in range(40)]
        for i in range(40):
            child = crossover_trees(trees[i], trees[(i + 7) % 40], rng, allow_funding=True)
            mut = mutate_tree(child, rng, allow_funding=True)
            for cand in (child, mut):
                self.assertLessEqual(cand.depth, MAX_TREE_DEPTH)
                self.assertLessEqual(cand.node_count, MAX_TREE_NODES)
                self.assertTrue(is_nontrivial_tree(cand))
                self.assertRegex(cand.to_dna(), _SAFE_DNA_RE)

        # Commutative & double-negation canonicalization deduplicates equivalent math
        c1 = canonicalize_tree(parse_gp_dna("add-wick_4-ret_8"))
        c2 = canonicalize_tree(parse_gp_dna("add-ret_8-wick_4"))
        self.assertEqual(c1.to_dna(), c2.to_dna())
        self.assertEqual(canonicalize_tree(parse_gp_dna("neg-neg-ret_8")).to_dna(), "ret_8")

        # Reject self-canceling, pure-gate-root, and overly deep trees
        self.assertFalse(is_nontrivial_tree(parse_gp_dna("sub-ret_8-ret_8")))
        self.assertFalse(is_nontrivial_tree(parse_gp_dna("gt05-vsurge_20")))
        with self.assertRaises(SymbolicGpError):
            parse_gp_dna("tanh-ema8-zs24-diff4-ret_8")  # depth 4 > MAX_TREE_DEPTH=3
        self.assertGreater(
            parsimony_penalty(parse_gp_dna("sub-ret_8-mul-tanh-fundz_21-gt05-volr_8_32")),
            parsimony_penalty(parse_gp_dna("add-wick_4-ret_8")),
        )

    def test_strict_zero_lookahead_causality_with_settled_funding_alpha_and_beta(self) -> None:
        bars, funding_map = _make_bars_and_funding(300, step_ms=TIMEFRAME_MS["15m"])
        cut = 190

        # 1. Alpha `symbolic_gp` truncation & future-funding invariance (short_only downside shield + long_short)
        full_fund = align_causal_funding_to_bars([b.close_time_ms for b in bars], funding_map)
        # Inject extreme future funding shocks strictly AFTER bar `cut-1` to prove zero leakage
        shocked_map = dict(funding_map)
        for idx in range(cut, len(bars)):
            shocked_map[bars[idx].close_time_ms] = 0.25
        shocked_fund = align_causal_funding_to_bars([b.close_time_ms for b in bars[:cut]], shocked_map)

        s_full = Series.from_bars(bars, TIMEFRAME_MS["15m"], funding=full_fund)
        s_pref = s_full.truncate(cut)
        s_shock_pref = Series.from_bars(bars[:cut], TIMEFRAME_MS["15m"], funding=shocked_fund)

        params = {"dna": "sub-wick_4-tanh-fundz_21", "entry_th": 0.25, "exit_th": 0.05, "max_hold": 16}
        for direction in ("short_only", "long_short"):
            pos_full = build_positions(s_full, "symbolic_gp", params, direction)
            pos_pref = build_positions(s_pref, "symbolic_gp", params, direction)
            pos_shock = build_positions(s_shock_pref, "symbolic_gp", params, direction)
            self.assertEqual(pos_full[:cut], pos_pref)
            self.assertEqual(pos_pref, pos_shock)
            if direction == "short_only":
                self.assertTrue(all(p in (0, -1) for p in pos_full))
                self.assertIn(-1, pos_full)  # Fires downside Put / Synthetic-Put hedge during crash

        # 2. Beta `tf15m:gp_...` SignalProvider inside LGB154 1m backtest (unchanged grid physics)
        bars_1m, fund_1m = _make_bars_and_funding(320, step_ms=60_000)
        sig_spec = "tf5m:gp_0.08_0.12_sub-wick_4-tanh-fundz_9"
        prov_full = create_signal_provider(sig_spec)
        prov_pref = create_signal_provider(sig_spec)
        prov_full.bind_funding_rates(fund_1m)
        fund_1m_shocked = dict(fund_1m)
        fund_1m_shocked[bars_1m[220].close_time_ms + 1] = 0.99  # 1ms AFTER bar 220 close -> must NOT leak into bar <=220
        prov_pref.bind_funding_rates(fund_1m_shocked)

        decisions_full = [prov_full.on_closed_bar(b) for b in bars_1m]
        decisions_pref = [prov_pref.on_closed_bar(b) for b in bars_1m[:221]]
        self.assertEqual(decisions_full[:221], decisions_pref)
        self.assertTrue(all(d in (-1, 0, 1) for d in decisions_full))
        self.assertTrue(all(d in (-1, 1) for d in decisions_full[5:]))

        cfg = Lgb154Config.ethusdt_usdm_default()
        bt_res = run_lgb154_backtest(
            bars_1m[:180],
            cfg,
            signal_provider=create_signal_provider(sig_spec),
            funding_rates_8h=fund_1m,
        )
        self.assertGreaterEqual(bt_res.initial_capital, 1000.0)

    def test_evolution_and_alpha_beta_innovators_and_human_labels(self) -> None:
        # Multi-generation evolution produces distinct novel formulas and honors allow_funding=False on XAUUSD
        hist = [
            ("sub-wick_4-tanh-fundz_21", 2.4),
            ("mul-eff_16-gt05-vsurge_20", 1.9),
            ("add-wick_4-tanh-ret_8", 1.5),
        ]
        excluded = {dna for dna, _ in hist}
        gen_perp = evolve_gp_formulas(hist, 14, allow_funding=True, exclude_dnas=excluded, seed_tag="test_perp")
        self.assertEqual(len(gen_perp), 14)
        self.assertEqual(len({n.to_dna() for n in gen_perp} & excluded), 0)

        gen_spot = evolve_gp_formulas(hist, 12, allow_funding=False, exclude_dnas=excluded, seed_tag="test_xau")
        self.assertEqual(len(gen_spot), 12)
        for node in gen_spot:
            self.assertFalse(any(t.startswith("fundz_") for t in node.terminals_used()))

        with tempfile.TemporaryDirectory() as tmp:
            a_store = AlphaModelStore(Path(tmp) / "alpha")
            b_store = BetaModelStore(Path(tmp) / "beta")

            a_eth = generate_novel_alpha_specs(a_store, "ETHUSDT", 9, use_surrogate=False)
            a_xau = generate_novel_alpha_specs(a_store, "XAUUSD", 9, use_surrogate=False)
            gp_eth = [s for s in a_eth if s.family == "symbolic_gp"]
            gp_xau = [s for s in a_xau if s.family == "symbolic_gp"]
            self.assertGreaterEqual(len(gp_eth), 2)
            self.assertGreaterEqual(len(gp_xau), 2)
            # Confirm primary downside-protection (`short_only`: Long Put / Synthetic Long Put) representation
            self.assertTrue(any(s.direction == "short_only" for s in gp_eth))
            self.assertFalse(any("fundz_" in str(s.params.get("dna", "")) for s in gp_xau))

            b_batch = generate_novel_beta_batch(b_store, 10, use_surrogate=False)
            self.assertEqual(len(b_batch), 10)
            gp_beta = [x for x in b_batch if ":gp_" in x["signal_spec"]]
            self.assertGreaterEqual(len(gp_beta), 1)

            # Verify ML Surrogate AST feature parity & Portal/Library human-readable formula rendering
            af = extract_alpha_features(gp_eth[0])
            self.assertEqual(af.get("gp:is_gp"), 1.0)
            bf = extract_beta_features(gp_beta[0])
            self.assertEqual(bf.get("gp:is_gp"), 1.0)

            alpha_title = humanize_alpha_model({"trial_number": 99, **gp_eth[0].to_dict()})
            self.assertIn("GP [", alpha_title)
            beta_sig_lbl = humanize_beta_signal(gp_beta[0]["signal_spec"].split("@")[0])
            self.assertIn("GP(", beta_sig_lbl)

            a_det = _describe_alpha_details(gp_eth[0].to_dict(), {})
            self.assertIn("Symbolic GP", a_det["signal_formula"])
            b_det = _describe_beta_details({"signal_spec": gp_beta[0]["signal_spec"]}, {})
            self.assertIn("Symbolic GP", b_det["signal_formula"])


if __name__ == "__main__":
    unittest.main()
