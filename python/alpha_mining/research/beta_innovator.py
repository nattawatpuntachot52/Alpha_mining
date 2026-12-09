"""Autonomous Round-Diverse Hypothesis Generator for Beta Mining (`<= 2.0 ETH` cap).

Generates strictly unmined `<signal>@<spacing>@<tp>@<size>` candidates with genuine intra-round and
cross-round innovation across:
- **15 distinct Signal Families** on causal higher-timeframe bars (`5m`, `15m`, `30m`: strictly >1m & <1h),
  including Thermodynamic Entropy, Asymmetric Semivariance Skew, Volatility Squeeze, Hawkes Exhaustion,
  Hooke Spring, Reynolds Laminar, Kinematic Brake, Adaptive Kalman ER, VWAP Z-Score, Liquidity Sweep,
  Supertrend, EMA Cross, RSI Trend, RSI Reversion, and Heikin-Ashi.
- **Spacing >= 0.1% strictly 1 decimal digit** across Fixed (`0.1`..`2.0%`) and all 5 Dynamic Volatility/
  Inventory families (`atr`, `parkinson`, `logret`, `ewma_logret`, `inv_step`).
- **Per-order Order Size strictly `[0.01, 0.05] ETH`** across Fixed and Dynamic controllers.
- **Maximal Per-Round Diversity Picker** ensuring each 10-model round explores multiple signal families,
  spacings, timeframes, TP regimes, and sizing mechanisms rather than repeating variations of one idea.
"""

from __future__ import annotations

from collections import Counter
import random
import re
from typing import Any, Iterator

from ..ml.surrogate_search import (
    beta_quality_and_pass,
    build_beta_surrogate_from_store,
    extract_beta_features,
)
from ..ml.symbolic_gp import evolve_gp_formulas, format_gp_formula
from ..strategy.lgb154 import (
    create_signal_provider,
    create_size_provider,
    create_spacing_provider,
    parse_beta_model_spec_full,
)
from .beta_store import BetaModelStore

BETA_SIGNAL_TIMEFRAMES: tuple[str, ...] = ("5m", "15m", "30m")

# 19 distinct signal families (newest inventory-turnover & regime families listed first for catalog priority)
_SIGNAL_POOL: tuple[tuple[str, str], ...] = (
    ("choppiness_grid", "choppiness_grid_20_50"),
    ("hurst_vr", "hurst_vr_4_48_1.15"),
    ("amihud_abs", "amihud_abs_30_0.35"),
    ("mtf_brake", "mtf_brake_8_24_6"),
    ("thermo_grid", "thermo_grid_36_6_0.82"),
    ("asym_skew", "asym_skew_32_0.25"),
    ("squeeze_pulse", "squeeze_pulse_20_2.0_1.5"),
    ("hawkes_flow", "hawkes_flow_24_0.85_1.4"),
    ("reynolds_lam", "reynolds_lam_30_0.45"),
    ("spring_hooke", "spring_hooke_45_-0.5_0.6"),
    ("kinematic_brake", "kinematic_brake_20_0.25"),
    ("kalman_er", "kalman_er_30_0.55"),
    ("vwap_z", "vwap_z_60_-0.6_0.4"),
    ("sweep_rev", "sweep_rev_30"),
    ("supertrend", "supertrend_14_4"),
    ("ema", "ema_20_50"),
    ("rsi_trend", "rsi_trend_28_50_50"),
    ("rsi_reversion", "rsi_reversion_14_40_60"),
    ("ha", "ha"),
    ("choppiness_grid", "choppiness_grid_28_54"),
    ("hurst_vr", "hurst_vr_6_60_1.10"),
    ("amihud_abs", "amihud_abs_45_0.30"),
    ("mtf_brake", "mtf_brake_10_30_8"),
    ("thermo_grid", "thermo_grid_48_6_0.78"),
    ("asym_skew", "asym_skew_48_0.20"),
    ("squeeze_pulse", "squeeze_pulse_30_2.0_1.4"),
    ("hawkes_flow", "hawkes_flow_36_0.88_1.3"),
    ("reynolds_lam", "reynolds_lam_45_0.40"),
    ("spring_hooke", "spring_hooke_60_-0.7_0.5"),
    ("kinematic_brake", "kinematic_brake_30_0.20"),
    ("kalman_er", "kalman_er_45_0.50"),
    ("vwap_z", "vwap_z_90_-0.8_0.5"),
    ("sweep_rev", "sweep_rev_45"),
    ("supertrend", "supertrend_10_3"),
    ("ema", "ema_13_55"),
    ("rsi_trend", "rsi_trend_21_50_50"),
)

# Strictly >= 0.1% and 1 decimal digit across Fixed and all 7 Dynamic Spacing families + Time-Decay Net TP
_SPACING_SPECS: tuple[tuple[str, str, tuple[str, ...]], ...] = (
    ("asym_vol", "asym_vol_60_2.8_5.5_0.2_1.6", ("net_decay_1.2_0.25_24", "net_dyn", "net_fixed_1.0")),
    ("asym_vol", "asym_vol_45_2.4_5.0_0.2_1.4", ("net_decay_1.0_0.25_18", "net_dyn", "net_fixed_0.8")),
    ("inv_convex", "inv_convex_0.2_2.8_4.0_0.2_1.8", ("net_decay_1.2_0.25_24", "net_dyn", "net_fixed_1.0")),
    ("inv_convex", "inv_convex_0.3_3.2_4.5_0.3_2.0", ("net_decay_1.5_0.30_36", "net_dyn", "net_fixed_1.2")),
    ("fixed", "fixed_0.1", ("net_fixed_0.4", "net_fixed_0.6", "net_dyn")),
    ("fixed", "fixed_0.2", ("net_fixed_0.5", "net_fixed_0.8", "net_dyn")),
    ("fixed", "fixed_0.3", ("net_fixed_0.8", "net_fixed_1.0", "net_decay_1.0_0.25_24")),
    ("fixed", "fixed_0.4", ("net_fixed_1.0", "net_fixed_1.5", "net_decay_1.2_0.25_24")),
    ("fixed", "fixed_0.5", ("net_fixed_1.0", "net_fixed_1.5", "net_decay_1.5_0.30_36")),
    ("fixed", "fixed_0.6", ("net_fixed_1.2", "net_fixed_2.0", "net_fixed_2.5")),
    ("fixed", "fixed_0.8", ("net_fixed_1.5", "net_fixed_2.0", "net_fixed_3.0")),
    ("fixed", "fixed_1.0", ("net_fixed_2.0", "net_fixed_3.0", "net_fixed_4.0")),
    ("fixed", "fixed_1.2", ("net_fixed_2.0", "net_fixed_3.0", "net_fixed_4.0")),
    ("fixed", "fixed_1.5", ("net_fixed_2.5", "net_fixed_3.0", "net_fixed_5.0")),
    ("fixed", "fixed_2.0", ("net_fixed_3.0", "net_fixed_4.0", "net_fixed_5.0")),
    ("atr", "atr_45_3.2_0.1_1.2", ("net_dyn", "net_decay_1.0_0.25_24", "net_fixed_1.0")),
    ("atr", "atr_60_4.5_0.1_1.5", ("net_dyn", "net_decay_1.2_0.25_24", "net_fixed_1.2")),
    ("parkinson", "parkinson_45_3.5_0.1_1.4", ("net_dyn", "net_decay_1.2_0.25_24", "net_fixed_1.0")),
    ("parkinson", "parkinson_60_4.2_0.1_1.8", ("net_dyn", "net_fixed_1.2", "net_fixed_2.0")),
    ("logret", "logret_60_3.8_0.1_1.2", ("net_dyn", "net_fixed_0.8", "net_fixed_1.5")),
    ("logret", "logret_90_4.8_0.1_1.6", ("net_dyn", "net_fixed_1.0", "net_fixed_2.0")),
    ("ewma", "ewma_logret_30_3.5_1.6_0.1_1.4", ("net_dyn", "net_decay_1.0_0.25_24", "net_fixed_1.0")),
    ("ewma", "ewma_logret_60_4.8_1.8_0.1_1.8", ("net_dyn", "net_fixed_1.2", "net_fixed_2.0")),
    ("inv_step", "inv_step_0.1_3.0_1.6_0.1_1.5", ("net_dyn", "net_decay_1.2_0.25_24", "net_fixed_1.0")),
    ("inv_step", "inv_step_0.2_3.5_2.0_0.1_2.0", ("net_dyn", "net_fixed_1.5", "net_fixed_2.5")),
)

# Order size specs strictly within [0.01, 0.05] ETH (including Drawdown-Throttled Constant-USD)
_SIZE_SPECS: tuple[str, ...] = (
    "size_usddd_45_0.01_0.05_1.2",
    "size_usddd_60_0.01_0.05_1.5",
    "size_fixed_0.01",
    "size_usd_35_0.01_0.05",
    "size_prog_0.01_0.05",
    "size_invvol_0.025_60_0.10",
    "size_eqpct_0.50_0.01_0.05",
    "size_fixed_0.02",
    "size_usd_50_0.01_0.05",
    "size_fixed_0.03",
    "size_prog_0.015_0.05",
    "size_usd_75_0.01_0.05",
    "size_fixed_0.04",
    "size_fixed_0.05",
)


def _slugify(sig_spec: str) -> str:
    return re.sub(r"[^a-z0-9]+", "_", sig_spec.strip().lower()).strip("_")


def _validate_one_digit_spacing(sp_part: str) -> None:
    sp_prov = create_spacing_provider(sp_part)
    if sp_prov.min_spacing_pct < 0.1 - 1e-12:
        raise ValueError(f"beta_innovator spacing {sp_part!r} min {sp_prov.min_spacing_pct} < 0.1%")
    low = sp_part.strip().lower()
    parts = low.split("_")
    checked_vals: list[float] = []
    if parts[0] == "fixed" and len(parts) == 2:
        checked_vals.append(float(parts[1]))
    elif parts[0] in {"atr", "parkinson", "logret"} and len(parts) == 5:
        checked_vals.extend((float(parts[3]), float(parts[4])))
    elif len(parts) == 7 and parts[0] == "ewma" and parts[1] == "logret":
        checked_vals.extend((float(parts[5]), float(parts[6])))
    elif len(parts) == 7 and parts[0] == "inv" and parts[1] == "step":
        checked_vals.extend((float(parts[2]), float(parts[5]), float(parts[6])))
    elif len(parts) == 7 and parts[0] == "asym" and parts[1] == "vol":
        checked_vals.extend((float(parts[5]), float(parts[6])))
    elif len(parts) == 7 and parts[0] == "inv" and parts[1] == "convex":
        checked_vals.extend((float(parts[2]), float(parts[5]), float(parts[6])))
    for v in checked_vals:
        if abs(v - round(v, 1)) > 1e-9 or v < 0.1 - 1e-12:
            raise ValueError(f"spacing value {v!r} in {sp_part!r} must be >= 0.1 with 1 decimal digit")


def _build_diverse_candidates() -> list[dict[str, str]]:
    """Build deterministic multi-axis candidate pool covering all Signal x TF x Spacing x TP x Size combos."""
    items: list[dict[str, str]] = []
    rng = random.Random(20261202)
    n_sp = len(_SPACING_SPECS)
    n_sz = len(_SIZE_SPECS)
    n_tf = len(BETA_SIGNAL_TIMEFRAMES)

    for layer in range(3):
        for sig_idx, (sig_fam, sig_base) in enumerate(_SIGNAL_POOL):
            for sp_offset in range(n_sp):
                sp_idx = (sig_idx * 3 + layer * 7 + sp_offset) % n_sp
                sp_fam, sp_spec, tp_choices = _SPACING_SPECS[sp_idx]
                tf = BETA_SIGNAL_TIMEFRAMES[(sig_idx + layer + sp_offset) % n_tf]
                tp_spec = tp_choices[(sig_idx + sp_offset + layer) % len(tp_choices)]
                sz_spec = _SIZE_SPECS[(sig_idx * 5 + layer * 3 + sp_offset) % n_sz]
                full_spec = f"tf{tf}:{sig_base}@{sp_spec}@{tp_spec}@{sz_spec}"
                items.append(
                    {
                        "spec": full_spec,
                        "sig_family": sig_fam,
                        "tf": tf,
                        "sp_family": sp_fam,
                        "sp_spec": sp_spec,
                        "tp_spec": tp_spec,
                        "sz_spec": sz_spec,
                        "theme": f"innov_{sig_fam}_{sp_fam}",
                        "hypothesis": (
                            f"Beta Innovation [{tf} {sig_fam}] x [{sp_spec} | {tp_spec} | {sz_spec}]: "
                            f"evaluates {sig_base} on {tf} closed bars with 1-digit >={sp_prov_min(sp_spec):.1f}% spacing "
                            "on 1m Grid/DD under <=2.0 ETH cap."
                        ),
                    }
                )
    # Shuffle within slices after the first curated tier so long-term runs avoid stale ordering
    head = items[:120]
    tail = items[120:]
    rng.shuffle(tail)
    return head + tail


def sp_prov_min(sp_spec: str) -> float:
    return 0.1 if not sp_spec.startswith("fixed_") else float(sp_spec.split("_", 1)[1])


def _candidate_stream() -> Iterator[tuple[str, str, str]]:
    for item in _build_diverse_candidates():
        yield item["spec"], item["theme"], item["hypothesis"]


def _extract_historical_beta_gp_records(store: BetaModelStore) -> tuple[list[tuple[str, float]], set[str]]:
    """Extract `(dna, quality_score)` and mined DNA set from historical GP trials in BetaModelStore."""
    records: list[tuple[str, float]] = []
    mined_dnas: set[str] = set()
    loader = getattr(store, "load_all_models", None)
    if not callable(loader):
        return records, mined_dnas
    for loaded in loader():
        lm = getattr(loaded, "latest_metrics", None) or {}
        raw_spec = str(lm.get("signal_spec") or (getattr(loaded, "spec", {}) or {}).get("signal_spec") or "")
        if not raw_spec:
            continue
        sig_only, _sp, _tp, _sz = parse_beta_model_spec_full(raw_spec)
        body = sig_only.split(":", 1)[-1].strip().lower()
        if not body.startswith("gp_"):
            continue
        parts = body.split("_", 3)
        if len(parts) != 4 or not parts[3]:
            continue
        dna = parts[3]
        mined_dnas.add(dna)
        qual, _passed = beta_quality_and_pass(lm)
        records.append((dna, qual))
    return records, mined_dnas


def _build_evolved_gp_beta_candidates(
    store: BetaModelStore,
    mined_specs: set[str],
    next_idx: int,
    count: int = 18,
) -> list[dict[str, str]]:
    """Synthesize evolved Symbolic GP signal candidates while keeping LGB154 Grid mechanics unchanged."""
    hist_records, mined_dnas = _extract_historical_beta_gp_records(store)
    # Also mark any GP DNAs passed in `mined_specs` (e.g. intra-day exclude_specs)
    for ms in mined_specs:
        body = ms.split("@", 1)[0].split(":", 1)[-1].strip().lower()
        if body.startswith("gp_"):
            parts = body.split("_", 3)
            if len(parts) == 4 and parts[3]:
                mined_dnas.add(parts[3])

    trees = evolve_gp_formulas(
        hist_records,
        count,
        allow_funding=True,
        exclude_dnas=mined_dnas,
        seed_tag=f"beta_trial_{next_idx}",
    )
    thresholds: tuple[tuple[str, str], ...] = (
        ("0.08", "0.12"),
        ("0.12", "0.18"),
        ("0.15", "0.22"),
        ("0.05", "0.10"),
    )
    out: list[dict[str, str]] = []
    for i, tree in enumerate(trees):
        dna = tree.to_dna()
        tf = BETA_SIGNAL_TIMEFRAMES[i % len(BETA_SIGNAL_TIMEFRAMES)]
        buy_th, sell_th = thresholds[i % len(thresholds)]
        sp_fam, sp_spec, tp_choices = _SPACING_SPECS[(i * 3) % len(_SPACING_SPECS)]
        tp_spec = tp_choices[i % len(tp_choices)]
        sz_spec = _SIZE_SPECS[(i * 5) % len(_SIZE_SPECS)]
        sig_spec = f"tf{tf}:gp_{buy_th}_{sell_th}_{dna}"
        full_spec = f"{sig_spec}@{sp_spec}@{tp_spec}@{sz_spec}"
        if full_spec in mined_specs:
            continue
        formula_str = format_gp_formula(tree)
        out.append(
            {
                "spec": full_spec,
                "sig_family": "gp",
                "tf": tf,
                "sp_family": sp_fam,
                "sp_spec": sp_spec,
                "tp_spec": tp_spec,
                "sz_spec": sz_spec,
                "theme": "innov_symbolic_gp",
                "hypothesis": (
                    f"Symbolic GP Signal Evolution [{tf}] score={formula_str} "
                    f"(buy>={buy_th}, pause/sell<=-{sell_th}; nodes={tree.node_count}, depth={tree.depth}) "
                    f"on unchanged LGB154 Grid [{sp_spec} | {tp_spec} | {sz_spec}]."
                ),
            }
        )
    return out


def generate_novel_beta_batch(
    store: BetaModelStore,
    batch_size: int,
    *,
    exclude_specs: set[str] | None = None,
    use_surrogate: bool = True,
) -> list[dict[str, Any]]:
    """Generate `batch_size` maximally diverse, ML-surrogate-guided unmined Beta specs (`>=0.1%` 1-digit spacing, `[0.01,0.05]` size)."""
    if batch_size <= 0:
        return []
    catalog = store.load_catalog()
    existing = catalog.get("models") or {}
    mined_specs = {str(info.get("signal_spec", "")).strip() for info in existing.values()}
    if exclude_specs:
        mined_specs |= set(exclude_specs)
    next_idx = int(catalog.get("total_trials", 0))

    # Track already-mined signal families globally so genuinely new families get slight priority boost
    seen_families_global = {
        str(info.get("signal_name", "")).split(":", 1)[-1].split("_")[0]
        for info in existing.values()
        if info.get("signal_name")
    }

    # Fit Bayesian Ridge + UCB Surrogate on historical catalog (pass + fail) when enough trials exist
    surrogate = None
    if use_surrogate:
        ranker, _f, _q, _p = build_beta_surrogate_from_store(store)
        if ranker.is_ready:
            surrogate = ranker

    gp_candidates = _build_evolved_gp_beta_candidates(store, mined_specs, next_idx, count=max(12, batch_size * 2))
    pool = [item for item in [*gp_candidates, *_build_diverse_candidates()] if item["spec"] not in mined_specs]
    dedup_pool: list[dict[str, str]] = []
    seen_pool: set[str] = set()
    for item in pool:
        if item["spec"] not in seen_pool:
            seen_pool.add(item["spec"])
            dedup_pool.append(item)

    batch_sig_fams: Counter[str] = Counter()
    batch_sp_specs: Counter[str] = Counter()
    batch_sp_fams: Counter[str] = Counter()
    batch_tfs: Counter[str] = Counter()
    batch_tps: Counter[str] = Counter()
    batch_szs: Counter[str] = Counter()
    picked_items: list[tuple[dict[str, str], dict[str, float] | None]] = []

    scan_cap = len(dedup_pool) if surrogate is not None else min(len(dedup_pool), max(350, batch_size * 40))
    remaining = dedup_pool[:scan_cap]

    # Pre-score unmined pool with ML surrogate UCB (exploitation + exploration uncertainty)
    pred_by_spec: dict[str, dict[str, float]] = {}
    if surrogate is not None:
        for item in remaining:
            pred = surrogate.predict(extract_beta_features(item))
            pred_by_spec[item["spec"]] = {
                "mu_quality": round(pred.mu_quality, 4),
                "sigma_quality": round(pred.sigma_quality, 4),
                "p_pass": round(pred.p_pass, 4),
                "ucb_score": round(pred.ucb_score, 4),
            }

    while len(picked_items) < batch_size and remaining:
        best_idx = 0
        best_score = float("inf")
        for idx, item in enumerate(remaining):
            sig_fam = item["sig_family"]
            sp_spec = item["sp_spec"]
            sp_fam = item["sp_family"]
            tf = item["tf"]
            tp_spec = item["tp_spec"]
            sz_spec = item["sz_spec"]

            score = (
                1000.0 * batch_sig_fams[sig_fam]
                + 500.0 * batch_sp_specs[sp_spec]
                + 150.0 * batch_sp_fams[sp_fam]
                + 90.0 * batch_tfs[tf]
                + 40.0 * batch_tps[tp_spec]
                + 40.0 * batch_szs[sz_spec]
            )
            ml_pred = pred_by_spec.get(item["spec"])
            if ml_pred is not None:
                # Higher UCB reduces minimization score while preserving intra-round diversity caps
                score -= 12.0 * ml_pred["ucb_score"]
                score += idx * 1e-6
            else:
                score += idx * 0.01
            if sig_fam.split("_", 1)[0] not in seen_families_global and batch_sig_fams[sig_fam] == 0:
                score -= 50.0
            if score < best_score:
                best_score = score
                best_idx = idx

        chosen = remaining.pop(best_idx)
        spec = chosen["spec"]
        create_signal_provider(spec)
        parts = spec.split("@")
        sig_part, sp_part, _tp_part, sz_part = parts[0].strip().lower(), parts[1].strip().lower(), parts[2], parts[3]
        if not sig_part.startswith(("tf5m:", "tf15m:", "tf30m:")):
            raise ValueError(f"beta_innovator signal {sig_part!r} must use 5m/15m/30m (>1m and <1h)")
        _validate_one_digit_spacing(sp_part)
        sz_prov = create_size_provider(sz_part)
        if sz_prov.min_order_qty < 0.01 - 1e-12 or sz_prov.max_order_qty > 0.05 + 1e-12:
            raise ValueError(
                f"beta_innovator size {sz_part!r} [{sz_prov.min_order_qty}, {sz_prov.max_order_qty}] "
                "must stay within [0.01, 0.05] ETH per-order range"
            )

        mined_specs.add(spec)
        batch_sig_fams[chosen["sig_family"]] += 1
        batch_sp_specs[chosen["sp_spec"]] += 1
        batch_sp_fams[chosen["sp_family"]] += 1
        batch_tfs[chosen["tf"]] += 1
        batch_tps[chosen["tp_spec"]] += 1
        batch_szs[chosen["sz_spec"]] += 1
        picked_items.append((chosen, pred_by_spec.get(spec)))

    out: list[dict[str, Any]] = []
    for chosen, ml_pred in picked_items:
        next_idx += 1
        spec = chosen["spec"]
        mid = f"beta_{next_idx:03d}_{_slugify(spec)}"[:64].rstrip("_")
        tags = ["beta_mining", chosen["theme"]]
        hyp = chosen["hypothesis"]
        if ml_pred is not None:
            tags.append("ml_surrogate")
            hyp = (
                f"{hyp} [ML-UCB={ml_pred['ucb_score']:+.2f}, "
                f"mu={ml_pred['mu_quality']:+.2f}, sigma={ml_pred['sigma_quality']:.2f}, "
                f"p_pass={ml_pred['p_pass']:.0%}]"
            )
        entry: dict[str, Any] = {
            "model_id": mid,
            "signal_spec": spec,
            "hypothesis": hyp,
            "tags": tags,
        }
        if ml_pred is not None:
            entry["ml_surrogate"] = ml_pred
        out.append(entry)
    return out
