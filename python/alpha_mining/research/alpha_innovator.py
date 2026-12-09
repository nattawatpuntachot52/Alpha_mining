"""Autonomous Signal-Only Hypothesis Generator for Alpha Mining (`sl_pct=0, tp_pct=0, time_stop_bars=0`).

Eliminates stale `top_leaders_refresh` repetition when the static queue finishes by synthesizing
strictly unmined, economically interpretable causal Signal candidates across:
1. Statistical Regime Switchers (`hurst_variance_regime`, `kalman_efficiency_trend`, `asymmetric_semivariance`)
2. Volume & Liquidity Microstructure (`vwap_volume_dislocation`, `liquidity_sweep_reversal`)
3. Open-Ended Two-Layer Compositional Signals (`compositional_signal` pairing Regime Gates x Entry Triggers)
4. OOS-Winner-Guided Signal Horizon Mutations (mutating Signal structure only — execution/sizing locked!)
"""

from __future__ import annotations

from collections import Counter
from typing import Iterator

from ..ml.surrogate_search import (
    alpha_quality_and_pass,
    build_alpha_surrogate_from_store,
    extract_alpha_features,
)
from ..ml.symbolic_gp import evolve_gp_formulas, format_gp_formula
from .alpha_spec import AlphaSpec, parse_spec
from .alpha_store import AlphaModelStore


def _extract_historical_alpha_gp_records(
    store: AlphaModelStore,
    symbol: str,
) -> tuple[list[tuple[str, float]], set[str]]:
    """Extract `(dna, oos_quality)` and mined DNA set for `symbolic_gp` trials in AlphaModelStore."""
    import json

    records: list[tuple[str, float]] = []
    mined_dnas: set[str] = set()
    catalog = store.load_catalog()
    for mid, info in (catalog.get("models") or {}).items():
        if str(info.get("family", "")) != "symbolic_gp":
            continue
        sp_path = store.models_dir / mid / "spec.json"
        m_path = store.models_dir / mid / "latest_metrics.json"
        dna = ""
        if sp_path.is_file():
            try:
                sp = json.loads(sp_path.read_text(encoding="utf-8"))
                dna = str((sp.get("params") or {}).get("dna", "")).strip().lower()
            except OSError:
                dna = ""
        if not dna:
            continue
        if str(info.get("symbol", "")).upper() == symbol.upper():
            mined_dnas.add(dna)
        if m_path.is_file():
            try:
                lm = json.loads(m_path.read_text(encoding="utf-8"))
                qual, _p = alpha_quality_and_pass(lm)
                # Bonus weight when matching the target symbol & short_only downside-protection mode
                if str(info.get("symbol", "")).upper() == symbol.upper():
                    qual += 0.15
                if str(info.get("direction", "")) == "short_only":
                    qual += 0.10
                records.append((dna, qual))
            except OSError:
                pass
    return records, mined_dnas


def _build_evolved_gp_alpha_specs(
    store: AlphaModelStore,
    symbol: str,
    preferred_tfs: tuple[str, ...],
    mined_keys: set[str],
    count: int = 24,
) -> list[AlphaSpec]:
    """Evolve Symbolic GP directional signal formulas (`short_only` downside hedge timing + `long_short` / `long_only`)."""
    allow_funding = symbol.upper() in {"ETHUSDT", "NASDAQ"}
    hist_records, mined_dnas = _extract_historical_alpha_gp_records(store, symbol)
    total_trials = int((store.load_catalog().get("total_trials") or 0))
    trees = evolve_gp_formulas(
        hist_records,
        count,
        allow_funding=allow_funding,
        exclude_dnas=mined_dnas,
        seed_tag=f"alpha_{symbol}_{total_trials}_{len(mined_keys)}",
    )
    tfs = list(dict.fromkeys([*preferred_tfs, "1h", "4h", "30m", "15m"]))
    # Prioritize downside-protection timing (`short_only`) alongside `long_short` and `long_only`
    dir_cycle = ("short_only", "short_only", "long_short", "long_only")
    th_cycle: tuple[tuple[float, float, int], ...] = (
        (0.35, 0.10, 0),
        (0.45, 0.12, 18),
        (0.30, 0.08, 24),
        (0.50, 0.15, 0),
    )
    out: list[AlphaSpec] = []
    for i, tree in enumerate(trees):
        dna = tree.to_dna()
        tf = tfs[i % len(tfs)]
        direction = dir_cycle[i % len(dir_cycle)]
        entry_th, exit_th, max_hold = th_cycle[i % len(th_cycle)]
        formula_str = format_gp_formula(tree)
        mode_note = (
            "Downside Hedge Signal Timing (-1 downside / 0 flat)"
            if direction == "short_only"
            else ("Upside Signal Timing (+1 upside / 0 flat)" if direction == "long_only" else "Bidirectional Symbolic GP Signal Timing")
        )
        spec = parse_spec(
            {
                "symbol": symbol,
                "timeframe": tf,
                "family": "symbolic_gp",
                "params": {
                    "dna": dna,
                    "entry_th": entry_th,
                    "exit_th": exit_th,
                    "max_hold": max_hold,
                },
                "direction": direction,
                "theme": "innov_symbolic_gp_downside" if direction == "short_only" else "innov_symbolic_gp",
                "hypothesis": (
                    f"{mode_note} on {symbol} {tf}: score={formula_str} "
                    f"(entry_th={entry_th}, exit_th={exit_th}, max_hold={max_hold}; "
                    f"nodes={tree.node_count}, depth={tree.depth})."
                ),
            }
        )
        if spec.key() not in mined_keys:
            out.append(spec)
    return out


def _candidate_stream_for_symbol(symbol: str, preferred_tfs: tuple[str, ...]) -> Iterator[AlphaSpec]:
    """Deterministic, open-ended generator of Signal-only AlphaSpecs (`sl=0, tp=0, time_stop=0`)."""
    tfs = list(dict.fromkeys([*preferred_tfs, "1h", "4h", "30m", "15m", "1d", "5m"]))
    dirs_for_sym = ("short_only", "long_short", "long_only")

    # 1. Interleaved round-robin streams across all novel & compositional mechanisms
    streams: list[list[AlphaSpec]] = []

    # Stream A: Hurst Variance-Ratio Statistical Regime Switchers
    s_hurst: list[AlphaSpec] = []
    for tf in tfs:
        for lag_q in (3, 4, 6, 8):
            for win in (36, 48, 72, 96):
                if win < lag_q * 4:
                    continue
                for band, z_e in ((0.12, 1.6), (0.16, 1.8), (0.20, 2.0)):
                    for d in dirs_for_sym:
                        s_hurst.append(
                            parse_spec(
                                {
                                    "symbol": symbol,
                                    "timeframe": tf,
                                    "family": "hurst_variance_regime",
                                    "params": {"lag_q": lag_q, "window": win, "vr_band": band, "z_entry": z_e},
                                    "direction": d,
                                    "theme": "innov_hurst_variance_regime",
                                    "hypothesis": (
                                        f"Signal-only Variance-Ratio VR({lag_q},{win}) on {symbol} {tf}: "
                                        f"follows momentum when VR>{1+band:.2f}, fades |z|>={z_e} when VR<{1-band:.2f}, flat in random walk."
                                    ),
                                }
                            )
                        )
    streams.append(s_hurst)

    # Stream B: Rolling VWAP + Volume Surge Dislocation (Absorption vs Thrust)
    s_vwap: list[AlphaSpec] = []
    for tf in tfs:
        for mode in ("absorption_reversion", "thrust_breakout"):
            for win in (20, 32, 48, 72):
                for z_v, v_m in ((1.6, 1.25), (2.0, 1.45), (2.3, 1.70)):
                    for hold in (6, 12):
                        for d in dirs_for_sym:
                            s_vwap.append(
                                parse_spec(
                                    {
                                        "symbol": symbol,
                                        "timeframe": tf,
                                        "family": "vwap_volume_dislocation",
                                        "params": {
                                            "window": win,
                                            "z_vwap": z_v,
                                            "vol_mult": v_m,
                                            "mode": mode,
                                            "max_hold": hold,
                                        },
                                        "direction": d,
                                        "theme": f"innov_vwap_{mode[:6]}",
                                        "hypothesis": (
                                            f"Signal-only VWAP({win}) {mode} on {symbol} {tf}: "
                                            f"requires |z|>={z_v} with relative volume >={v_m}x."
                                        ),
                                    }
                                )
                            )
    streams.append(s_vwap)

    # Stream C: Adaptive Kalman-Efficiency Signal-to-Noise Trend Filter
    s_kalman: list[AlphaSpec] = []
    for tf in tfs:
        for er_p in (12, 18, 28, 40):
            for sl_b in (3, 5, 8):
                for sl_th in (0.25, 0.40, 0.55):
                    for d in dirs_for_sym:
                        s_kalman.append(
                            parse_spec(
                                {
                                    "symbol": symbol,
                                    "timeframe": tf,
                                    "family": "kalman_efficiency_trend",
                                    "params": {
                                        "er_period": er_p,
                                        "slope_bars": sl_b,
                                        "slope_atr_thresh": sl_th,
                                        "fast": 3,
                                        "slow": 30,
                                    },
                                    "direction": d,
                                    "theme": "innov_kalman_efficiency",
                                    "hypothesis": (
                                        f"Signal-only Adaptive Kalman-ER({er_p}) on {symbol} {tf}: "
                                        f"enters only when {sl_b}-bar normalized slope >= {sl_th} ATR."
                                    ),
                                }
                            )
                        )
    streams.append(s_kalman)

    # Stream D: Stop-Hunt / Liquidity Sweep Microstructure & Semivariance Skew
    s_micro: list[AlphaSpec] = []
    for tf in tfs:
        for lb in (16, 24, 40, 60):
            for wk in (0.28, 0.38):
                for hold in (6, 10, 16):
                    for d in dirs_for_sym:
                        s_micro.append(
                            parse_spec(
                                {
                                    "symbol": symbol,
                                    "timeframe": tf,
                                    "family": "liquidity_sweep_reversal",
                                    "params": {"lookback": lb, "min_wick_ratio": wk, "hold_bars": hold},
                                    "direction": d,
                                    "theme": "innov_liquidity_sweep",
                                    "hypothesis": (
                                        f"Signal-only {lb}-bar liquidity sweep rejection (wick>={wk:.0%}) on {symbol} {tf}."
                                    ),
                                }
                            )
                        )
        for sw in (24, 36, 60):
            for sth in (0.22, 0.32, 0.42):
                for smode in ("momentum", "contrarian"):
                    for d in dirs_for_sym:
                        s_micro.append(
                            parse_spec(
                                {
                                    "symbol": symbol,
                                    "timeframe": tf,
                                    "family": "asymmetric_semivariance",
                                    "params": {"window": sw, "skew_thresh": sth, "mode": smode},
                                    "direction": d,
                                    "theme": "innov_semivariance_skew",
                                    "hypothesis": (
                                        f"Signal-only realized semivariance skew ({sw}b, thresh={sth}, {smode}) on {symbol} {tf}."
                                    ),
                                }
                            )
                        )
    streams.append(s_micro)

    # Stream E: Open-Ended Two-Layer Compositional Signals (Regime Gate x Trigger)
    s_comp: list[AlphaSpec] = []
    gates = [
        ("kalman_efficiency_trend", {"er_period": 16, "slope_bars": 4, "slope_atr_thresh": 0.25}),
        ("hurst_variance_regime", {"lag_q": 4, "window": 48, "vr_band": 0.12, "z_entry": 1.6}),
        ("asymmetric_semivariance", {"window": 36, "skew_thresh": 0.24, "mode": "momentum"}),
        ("rsi_regime", {"period": 14, "upper": 54, "mid": 50, "lower": 46}),
        ("heiken_ma_cross", {"ma": "ema", "fast": 9, "slow": 26}),
    ]
    triggers = [
        ("liquidity_sweep_reversal", {"lookback": 20, "min_wick_ratio": 0.28, "hold_bars": 8}, "dip_in_regime"),
        ("vwap_volume_dislocation", {"window": 24, "z_vwap": 1.6, "vol_mult": 1.25, "mode": "absorption_reversion", "max_hold": 8}, "dip_in_regime"),
        ("vwap_volume_dislocation", {"window": 24, "z_vwap": 1.5, "vol_mult": 1.30, "mode": "thrust_breakout", "max_hold": 10}, "filter"),
        ("donchian_breakout", {"entry": 24, "exit": 10}, "filter"),
        ("ibs_reversion", {"low_threshold": 0.20, "high_threshold": 0.80, "exit_long": 0.65, "exit_short": 0.35, "max_hold": 6}, "dip_in_regime"),
        ("impulse_efficiency", {"k": 3, "w": 20, "z_threshold": 1.8, "er_threshold": 0.72, "hold_bars": 10, "mode": "continuation"}, "agree"),
    ]
    for tf in tfs:
        for g_fam, g_p in gates:
            for e_fam, e_p, comb in triggers:
                if g_fam == e_fam:
                    continue
                for d in dirs_for_sym:
                    s_comp.append(
                        parse_spec(
                            {
                                "symbol": symbol,
                                "timeframe": tf,
                                "family": "compositional_signal",
                                "params": {
                                    "gate_family": g_fam,
                                    "gate_params": g_p,
                                    "entry_family": e_fam,
                                    "entry_params": e_p,
                                    "combine": comb,
                                },
                                "direction": d,
                                "theme": "innov_compositional_signal",
                                "hypothesis": (
                                    f"Compositional Signal ({g_fam} [{comb}] {e_fam}) on {symbol} {tf} — pure Signal innovation."
                                ),
                            }
                        )
                    )
    streams.append(s_comp)

    # Stream F: Physics-Inspired OHLC Signals (Kinematics, Damped Oscillator, Thermo Entropy, Fluid Reynolds)
    s_physics: list[AlphaSpec] = []
    for tf in tfs:
        for d in dirs_for_sym:
            for v_p, a_p, v_th in ((8, 5, 0.12), (12, 6, 0.15)):
                s_physics.append(
                    parse_spec(
                        {
                            "symbol": symbol,
                            "timeframe": tf,
                            "family": "kinematic_jerk_momentum",
                            "params": {"vel_period": v_p, "acc_period": a_p, "atr_period": 14, "v_thresh": v_th},
                            "direction": d,
                            "theme": "innov_physics_kinematic",
                            "hypothesis": f"Physics Kinematic Momentum (v={v_p}, a={a_p}, thr={v_th}) on {symbol} {tf}.",
                        }
                    )
                )
            for eq_p, c_d, z_e in ((24, 1.5, 1.5), (36, 1.8, 1.8)):
                s_physics.append(
                    parse_spec(
                        {
                            "symbol": symbol,
                            "timeframe": tf,
                            "family": "damped_oscillator_reversion",
                            "params": {"eq_period": eq_p, "atr_period": 14, "k": 1.0, "damping": c_d, "z_entry": z_e},
                            "direction": d,
                            "theme": "innov_physics_oscillator",
                            "hypothesis": f"Physics Hooke Damped Oscillator (eq={eq_p}, damp={c_d}, z={z_e}) on {symbol} {tf}.",
                        }
                    )
                )
            for win, h_m, dr_m in ((30, 1.25, 0.15), (45, 1.20, 0.25)):
                s_physics.append(
                    parse_spec(
                        {
                            "symbol": symbol,
                            "timeframe": tf,
                            "family": "thermo_entropy_regime",
                            "params": {"window": win, "entropy_max": h_m, "drift_min": dr_m},
                            "direction": d,
                            "theme": "innov_physics_entropy",
                            "hypothesis": f"Physics Thermo Shannon Entropy (win={win}, H<={h_m}) on {symbol} {tf}.",
                        }
                    )
                )
            for f_n, s_n, re_c in ((8, 28, 0.35), (10, 36, 0.45)):
                s_physics.append(
                    parse_spec(
                        {
                            "symbol": symbol,
                            "timeframe": tf,
                            "family": "fluid_reynolds_breakout",
                            "params": {"fast": f_n, "slow": s_n, "visc_period": 20, "re_crit": re_c},
                            "direction": d,
                            "theme": "innov_physics_reynolds",
                            "hypothesis": f"Physics Fluid Reynolds Breakout (fast={f_n}, slow={s_n}, Re>={re_c}) on {symbol} {tf}.",
                        }
                    )
                )
    streams.insert(0, s_physics)

    max_len = max(len(st) for st in streams)
    for idx in range(max_len):
        for st in streams:
            if idx < len(st):
                cand = st[idx]
                assert cand.sl_pct == 0.0 and cand.tp_pct == 0.0 and cand.time_stop_bars == 0
                yield cand


def generate_novel_alpha_specs(
    store: AlphaModelStore,
    symbol: str,
    quota: int,
    *,
    exclude_keys: set[str] | None = None,
    use_surrogate: bool = True,
) -> list[AlphaSpec]:
    """Generate `quota` strictly unmined Signal-only AlphaSpecs guided by Bayesian Ridge UCB surrogate."""
    if quota <= 0:
        return []
    catalog = store.load_catalog()
    mined_keys = {str(info.get("spec_key", "")) for info in (catalog.get("models") or {}).values()}
    if exclude_keys:
        mined_keys |= set(exclude_keys)

    # Inspect OOS Sharpe by timeframe for this symbol so high-signal timeframes are prioritized first
    tf_scores: dict[str, list[float]] = {}
    for mid, info in (catalog.get("models") or {}).items():
        if info.get("symbol") != symbol:
            continue
        m_path = store.models_dir / mid / "latest_metrics.json"
        if m_path.is_file():
            try:
                import json

                m = json.loads(m_path.read_text(encoding="utf-8"))
                tf = str(m.get("timeframe", ""))
                oos_sr = float(m.get("oos_sharpe_ann", 0.0))
                if tf:
                    tf_scores.setdefault(tf, []).append(oos_sr)
            except OSError:
                pass
    preferred_tfs = tuple(
        tf for tf, vals in sorted(tf_scores.items(), key=lambda kv: -(sum(kv[1]) / max(1, len(kv[1]))))
    ) or ("1h", "4h", "30m")

    surrogate = None
    if use_surrogate:
        ranker, _f, _q, _p = build_alpha_surrogate_from_store(store)
        if ranker.is_ready:
            surrogate = ranker

    gp_specs = _build_evolved_gp_alpha_specs(store, symbol, preferred_tfs, mined_keys, count=max(12, quota * 2))

    if surrogate is None:
        picked: list[AlphaSpec] = []
        # Interleave evolved Symbolic GP formulas with deterministic mechanisms during cold-start
        gp_iter = iter(gp_specs)
        det_iter = _candidate_stream_for_symbol(symbol, preferred_tfs)
        turn = 0
        while len(picked) < quota:
            turn += 1
            spec = next(gp_iter, None) if (turn % 3 == 1) else None
            if spec is None:
                spec = next(det_iter, None)
            if spec is None:
                spec = next(gp_iter, None)
            if spec is None:
                break
            k = spec.key()
            if k in mined_keys:
                continue
            mined_keys.add(k)
            picked.append(spec)
        return picked

    # Gather a diverse unmined candidate window (seeding evolved Symbolic GP formulas first) and select via UCB + diversity
    pool_cap = min(750, max(240, quota * 25))
    pool: list[AlphaSpec] = []
    seen_pool: set[str] = set()
    for spec in gp_specs:
        k = spec.key()
        if k not in mined_keys and k not in seen_pool:
            seen_pool.add(k)
            pool.append(spec)
    for spec in _candidate_stream_for_symbol(symbol, preferred_tfs):
        k = spec.key()
        if k in mined_keys or k in seen_pool:
            continue
        seen_pool.add(k)
        pool.append(spec)
        if len(pool) >= pool_cap:
            break

    ucb_by_key = {
        spec.key(): surrogate.predict(extract_alpha_features(spec)).ucb_score
        for spec in pool
    }
    mined_fam_dir: Counter[tuple[str, str]] = Counter(
        (str(info.get("family", "")), str(info.get("direction", "")))
        for info in (catalog.get("models") or {}).values()
    )
    fam_counts: Counter[str] = Counter()
    tf_counts: Counter[str] = Counter()
    dir_counts: Counter[str] = Counter()
    combo_counts: Counter[tuple[str, str]] = Counter()

    remaining = list(pool)
    picked_ml: list[AlphaSpec] = []
    while len(picked_ml) < quota and remaining:
        best_idx = 0
        best_score = float("inf")
        for idx, spec in enumerate(remaining):
            k = spec.key()
            novel_bonus = 0.0
            if mined_fam_dir[(spec.family, spec.direction)] < 5:
                if spec.family == "symbolic_gp" and spec.direction == "short_only" and dir_counts["short_only"] == 0:
                    novel_bonus = 12.0
                elif fam_counts[spec.family] == 0:
                    novel_bonus = 8.0
            score = (
                12.0 * combo_counts[(spec.family, spec.timeframe)]
                + 6.0 * fam_counts[spec.family]
                + 3.0 * tf_counts[spec.timeframe]
                + 1.5 * dir_counts[spec.direction]
                - 4.0 * ucb_by_key[k]
                - novel_bonus
                + idx * 1e-6
            )
            if score < best_score:
                best_score = score
                best_idx = idx
        chosen = remaining.pop(best_idx)
        mined_keys.add(chosen.key())
        fam_counts[chosen.family] += 1
        tf_counts[chosen.timeframe] += 1
        dir_counts[chosen.direction] += 1
        combo_counts[(chosen.family, chosen.timeframe)] += 1
        picked_ml.append(chosen)
    return picked_ml
