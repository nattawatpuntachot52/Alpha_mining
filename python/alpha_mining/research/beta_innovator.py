"""Autonomous Round-Adaptive Hypothesis Generator for Beta Mining (`max_position_quantity <= 2.0 ETH`).

Eliminates stale `top_leaders_refresh` repetition by generating strictly unmined `<signal>@<spacing>@<tp>@<size>`
candidates across 4 rotating round archetypes ("แล้วแต่รอบ" — varying Signal, Spacing %, TP %, and
Fixed vs Dynamic Size per round, always strictly bounded by `max_position_quantity <= 2.0 ETH`).
"""

from __future__ import annotations

import re
from typing import Any, Iterator

from ..strategy.lgb154 import create_signal_provider
from .beta_store import BetaModelStore


def _slugify(sig_spec: str) -> str:
    return re.sub(r"[^a-z0-9]+", "_", sig_spec.strip().lower()).strip("_")


def _candidate_stream() -> Iterator[tuple[str, str, str]]:
    """Open-ended interleaved generator of `(signal_spec, theme, hypothesis)` across 4 round archetypes."""
    signals_core = [
        "pure_grid",
        "kalman_er_30_0.55",
        "vwap_z_60_-0.6_0.4",
        "sweep_rev_30",
        "rsi_trend_28_50_50",
        "ema_20_50",
        "supertrend_14_4",
        "kalman_er_45_0.50",
        "vwap_z_90_-0.8_0.5",
        "sweep_rev_45",
        "rsi_trend_21_50_50",
        "ema_13_55",
        "ha_1m",
    ]

    # Archetype 1: Mid/Wide Fixed Spacing % x Swing NET TP % x Dynamic Size (Constant-USD / Progressive)
    arch_wide_dyn: list[tuple[str, str, str]] = []
    for sp in ("fixed_0.60", "fixed_0.80", "fixed_1.0", "fixed_1.25", "fixed_1.50", "fixed_0.50"):
        for tp in ("net_fixed_1.5", "net_fixed_2.0", "net_fixed_3.0", "net_fixed_4.0", "net_fixed_5.0", "net_fixed_2.5"):
            for sz in ("size_usd_85", "size_prog_0.015_0.055", "size_usd_70", "size_usd_100", "size_eqpct_0.85"):
                for sig in signals_core:
                    spec = f"{sig}@{sp}@{tp}@{sz}"
                    arch_wide_dyn.append(
                        (
                            spec,
                            "innov_wide_tp_dynsize",
                            f"Autonomous Beta Innovation: {sig} on {sp} grid with {tp} and dynamic {sz} under <=2.0 ETH cap.",
                        )
                    )

    # Archetype 2: Mid/Wide Fixed Spacing % x NET TP % x Fixed Order Size (rounds without dynamic size)
    arch_fixed_size: list[tuple[str, str, str]] = []
    for sp, q_fix in (
        ("fixed_0.50", "size_fixed_0.015"),
        ("fixed_0.75", "size_fixed_0.02"),
        ("fixed_1.0", "size_fixed_0.025"),
        ("fixed_1.25", "size_fixed_0.03"),
        ("fixed_0.40", "size_fixed_0.015"),
    ):
        for tp in ("net_fixed_1.0", "net_fixed_1.5", "net_fixed_2.0", "net_fixed_3.0", "net_fixed_4.0"):
            for sig in signals_core:
                spec = f"{sig}@{sp}@{tp}@{q_fix}"
                arch_fixed_size.append(
                    (
                        spec,
                        "innov_fixed_sp_tp_fixedsize",
                        f"Autonomous Beta Innovation (Fixed-Size Round): {sig} on {sp} grid + {tp} + {q_fix} under <=2.0 ETH cap.",
                    )
                )

    # Archetype 3: Dynamic Volatility/Range Spacing (Quiet-Top Floor >=0.35%) x NET TP x Fixed or Dynamic Size
    arch_dyn_spacing: list[tuple[str, str, str]] = []
    dyn_spacings = [
        "atr_60_4.5_0.40_1.60",
        "parkinson_60_4.2_0.40_1.60",
        "logret_90_4.8_0.40_1.60",
        "ewma_logret_45_4.5_1.7_0.40_1.60",
        "inv_step_0.38_3.2_1.6_0.38_1.70",
        "atr_90_5.0_0.50_1.80",
        "ewma_logret_60_5.0_1.8_0.50_1.80",
    ]
    for sp in dyn_spacings:
        for tp in ("net_dyn", "net_fixed_1.5", "net_fixed_2.5", "net_fixed_3.5"):
            for sz in ("size_usd_85", "size_fixed_0.02", "size_prog_0.015_0.05"):
                for sig in signals_core:
                    spec = f"{sig}@{sp}@{tp}@{sz}"
                    arch_dyn_spacing.append(
                        (
                            spec,
                            "innov_dyn_spacing_hybrid",
                            f"Autonomous Beta Innovation (Dynamic-Spacing Round): {sig} + {sp} + {tp} + {sz} under <=2.0 ETH cap.",
                        )
                    )

    streams = [arch_wide_dyn, arch_fixed_size, arch_dyn_spacing]
    max_len = max(len(st) for st in streams)
    for idx in range(max_len):
        for st in streams:
            if idx < len(st):
                yield st[idx]


def generate_novel_beta_batch(
    store: BetaModelStore,
    batch_size: int,
    *,
    exclude_specs: set[str] | None = None,
) -> list[dict[str, Any]]:
    """Generate `batch_size` strictly unmined Beta model definitions under the <=2.0 ETH rule."""
    if batch_size <= 0:
        return []
    catalog = store.load_catalog()
    existing = catalog.get("models") or {}
    mined_specs = {str(info.get("signal_spec", "")).strip() for info in existing.values()}
    if exclude_specs:
        mined_specs |= set(exclude_specs)
    next_idx = int(catalog.get("total_trials", 0))

    out: list[dict[str, Any]] = []
    for spec, theme, hyp in _candidate_stream():
        if spec in mined_specs:
            continue
        # Validate eagerly via create_signal_provider
        create_signal_provider(spec)
        mined_specs.add(spec)
        next_idx += 1
        mid = f"beta_{next_idx:03d}_{_slugify(spec)}"[:64].rstrip("_")
        out.append(
            {
                "model_id": mid,
                "signal_spec": spec,
                "hypothesis": hyp,
                "tags": ["beta_mining", theme],
            }
        )
        if len(out) >= batch_size:
            break
    return out
