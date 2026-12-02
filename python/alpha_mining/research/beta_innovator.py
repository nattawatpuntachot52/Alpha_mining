"""Autonomous Round-Adaptive Hypothesis Generator for Beta Mining (`max_position_quantity <= 2.0 ETH`).

Eliminates stale `top_leaders_refresh` repetition by generating strictly unmined `<signal>@<spacing>@<tp>@<size>`
candidates across 4 rotating round archetypes ("แล้วแต่รอบ" — varying Signal, Spacing %, TP %, and
Fixed vs Dynamic Size per round, always strictly bounded by `max_position_quantity <= 2.0 ETH`).
"""

from __future__ import annotations

import re
from typing import Any, Iterator

from ..strategy.lgb154 import create_signal_provider, create_size_provider
from .beta_store import BetaModelStore


BETA_SIGNAL_TIMEFRAMES: tuple[str, ...] = ("15m", "5m", "30m")


def _slugify(sig_spec: str) -> str:
    return re.sub(r"[^a-z0-9]+", "_", sig_spec.strip().lower()).strip("_")


def _candidate_stream() -> Iterator[tuple[str, str, str]]:
    """Open-ended interleaved generator of `(signal_spec, theme, hypothesis)` across 5m/15m/30m (>1m and <1h)."""
    base_signals = [
        "spring_hooke_45_-0.5_0.6",
        "reynolds_lam_30_0.45",
        "kinematic_brake_20_0.25",
        "kalman_er_30_0.55",
        "vwap_z_60_-0.6_0.4",
        "sweep_rev_30",
        "rsi_trend_28_50_50",
        "ema_20_50",
        "supertrend_14_4",
        "spring_hooke_60_-0.7_0.5",
        "reynolds_lam_45_0.40",
        "kinematic_brake_30_0.20",
        "kalman_er_45_0.50",
        "vwap_z_90_-0.8_0.5",
        "sweep_rev_45",
        "rsi_trend_21_50_50",
        "ema_13_55",
        "ha",
    ]
    signals_core = [f"tf{tf}:{sig}" for sig in base_signals for tf in BETA_SIGNAL_TIMEFRAMES]

    # Archetype 1: Broad-Coverage Churning Fixed Spacing % x Churning NET TP % x Dynamic Size (0.01-0.05 ETH/order)
    arch_wide_dyn: list[tuple[str, str, str]] = []
    for sp in ("fixed_0.40", "fixed_0.50", "fixed_0.60", "fixed_0.80", "fixed_1.0", "fixed_0.35"):
        for tp in ("net_fixed_1.0", "net_fixed_1.5", "net_fixed_2.0", "net_fixed_0.8", "net_fixed_2.5", "net_fixed_3.0"):
            for sz in (
                "size_usd_35_0.01_0.05",
                "size_usd_50_0.01_0.05",
                "size_usd_75_0.01_0.05",
                "size_prog_0.01_0.05",
                "size_invvol_0.025_60_0.10",
                "size_eqpct_0.50_0.01_0.05",
            ):
                for sig in signals_core:
                    spec = f"{sig}@{sp}@{tp}@{sz}"
                    arch_wide_dyn.append(
                        (
                            spec,
                            "innov_churn_dynsize_001_005",
                            f"Autonomous Beta Innovation: {sig} on {sp} grid with {tp} and dynamic {sz} (0.01-0.05 ETH/order, <=2.0 ETH cap).",
                        )
                    )

    # Archetype 2: Per-Round Fixed Order Sizing across 0.01-0.05 ETH x Churning Spacing & NET TP %
    arch_fixed_size: list[tuple[str, str, str]] = []
    for sp, q_fix in (
        ("fixed_0.35", "size_fixed_0.01"),
        ("fixed_0.40", "size_fixed_0.015"),
        ("fixed_0.50", "size_fixed_0.02"),
        ("fixed_0.60", "size_fixed_0.03"),
        ("fixed_0.80", "size_fixed_0.04"),
        ("fixed_1.0", "size_fixed_0.05"),
    ):
        for tp in ("net_fixed_0.8", "net_fixed_1.0", "net_fixed_1.5", "net_fixed_2.0", "net_fixed_2.5", "net_fixed_3.0"):
            for sig in signals_core:
                spec = f"{sig}@{sp}@{tp}@{q_fix}"
                arch_fixed_size.append(
                    (
                        spec,
                        "innov_churn_fixed_001_005",
                        f"Autonomous Beta Innovation (Fixed Size Round): {sig} on {sp} grid + {tp} + {q_fix} (0.01-0.05 ETH/order, <=2.0 ETH cap).",
                    )
                )

    # Archetype 3: Dynamic Volatility/Range Spacing (0.35%-1.50%) x Churning NET TP x 0.01-0.05 ETH Size
    arch_dyn_spacing: list[tuple[str, str, str]] = []
    dyn_spacings = [
        "atr_60_4.5_0.35_1.40",
        "parkinson_60_4.2_0.35_1.40",
        "logret_90_4.8_0.35_1.40",
        "ewma_logret_45_4.5_1.7_0.35_1.40",
        "inv_step_0.35_3.2_1.6_0.35_1.50",
        "atr_90_5.0_0.40_1.50",
        "ewma_logret_60_5.0_1.8_0.40_1.50",
    ]
    for sp in dyn_spacings:
        for tp in ("net_dyn", "net_fixed_1.0", "net_fixed_1.5", "net_fixed_2.5"):
            for sz in ("size_usd_45_0.01_0.05", "size_fixed_0.01", "size_prog_0.015_0.05", "size_invvol_0.025_60_0.10"):
                for sig in signals_core:
                    spec = f"{sig}@{sp}@{tp}@{sz}"
                    arch_dyn_spacing.append(
                        (
                            spec,
                            "innov_dyn_spacing_001_005",
                            f"Autonomous Beta Innovation (Dynamic-Spacing Churn): {sig} + {sp} + {tp} + {sz} (0.01-0.05 ETH/order, <=2.0 ETH cap).",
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
        # Validate eagerly via create_signal_provider & enforce >1m/<1h signal TF + [0.01, 0.05] ETH per-order range
        create_signal_provider(spec)
        sig_part = spec.split("@")[0].strip().lower()
        if not sig_part.startswith(("tf5m:", "tf15m:", "tf30m:")):
            raise ValueError(f"beta_innovator signal {sig_part!r} must use 5m/15m/30m (>1m and <1h)")
        sz_part = spec.split("@")[3]
        sz_prov = create_size_provider(sz_part)
        if sz_prov.min_order_qty < 0.01 - 1e-12 or sz_prov.max_order_qty > 0.05 + 1e-12:
            raise ValueError(
                f"beta_innovator size {sz_part!r} [{sz_prov.min_order_qty}, {sz_prov.max_order_qty}] "
                "must stay within [0.01, 0.05] ETH per-order range"
            )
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
