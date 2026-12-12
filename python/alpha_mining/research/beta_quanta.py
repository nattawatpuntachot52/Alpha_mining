"""Match one daily Beta idea to a reviewed, offline Quanta Brain size contrast.

The allow-listed export below contains operators, sizing rules and
digests only. No private runtime, notes, network, or ability to submit orders.
"""
from __future__ import annotations

import hashlib
import json
from decimal import Decimal
from typing import Any

from ..strategy.lgb154 import Lgb154Config, create_size_provider, round_down

# Exported from the local Quanta compiler's two linked views. This is a
# reusable research design, not a copy of its original experiment or results.
DAILY_CONTRAST = {
    "version": 1,
    "parent_proposal_id": "7fb4ff7d016621166ef4996cb4ddb6234ab693429d2f0b570aa63ccf6dff5f80",
    "source_snapshot": "db88dafd83660db56911ea8c9b4b42064bb535dcf72ffca57edf6d9b91f5b8f5",
    "rules_sha256": "be602a5c8fe19915cae9890d4fff83ad99e04b517a4c06145eed3a702678f48f",
    "operators": {
        "CAUSE@0.1.0": "single_factor_ablation",
        "MEASURE@0.1.0": "observability_audit",
        "METRIC@0.1.0": "paired_objectives",
        "PROOF@0.1.0": "boundary_cases",
        "TIME@0.1.0": "window_stress"
    },
    "axis": "size.power",
    "control_size": "size_prog_0.015_0.05",
    "challenger_size": "size_prog_0.015_0.05_1.30"
}

# Pin the entire reviewed contract, including the rule versions, axis and parent.
# A new export needs a review of the implementation and its boundary witnesses.
CONTRACT_SHA256 = "e63be4c48e62d6b1254b5d5e1eafc8c3940f04ece2727b183bb9a788092f0110"


def _digest(value: Any) -> str:
    return hashlib.sha256(json.dumps(value, sort_keys=True, separators=(",", ":")).encode()).hexdigest()


def _identity(spec: str) -> tuple:
    """Detect explicit vs implicit default power and equivalent decimal spellings."""
    prefix, _, size = spec.strip().lower().rpartition("@")
    parts = size.split("_")
    if parts[:2] == ["size", "prog"] and len(parts) in (4, 5):
        try:
            return prefix, float(parts[2]), float(parts[3]), float(parts[4]) if len(parts) == 5 else 1.15
        except ValueError:
            pass
    return (spec.strip().lower(),)


def _size_witness(control: str, challenger: str) -> list[str]:
    """Check the real providers and Beta quantity step before accepting a contrast."""
    cfg = Lgb154Config.ethusdt_usdm_default()
    providers = [create_size_provider(s) for s in (control, challenger)]
    if [getattr(p, "power", None) for p in providers] != [1.15, 1.30]:
        return []

    def sizes(inventory: float) -> list[Decimal]:
        values = [p.compute_order_qty(level_price=2000, zone_low=500, zone_high=5000,
                                      inventory_ratio=inventory) for p in providers]
        return [round_down(Decimal(f"{q:.6f}"), cfg.step_size) for q in values]

    if sizes(0) != [Decimal("0.015")] * 2 or sizes(1) != [Decimal("0.05")] * 2:
        return []
    a, b = sizes(0.5)
    return [str(a), str(b)] if a > b else []


def match_daily_pair(
    candidates: list[dict[str, Any]], existing: set[str], contract: dict[str, Any],
) -> list[dict[str, Any]]:
    """Use two existing slots. No metric reads, rerolls or ranking overrides."""
    if len(candidates) < 2 or _digest(contract) != CONTRACT_SHA256:
        return candidates
    a, b = contract["control_size"], contract["challenger_size"]
    witness = _size_witness(a, b)
    if not witness:
        return candidates

    seen = {_identity(spec) for spec in existing}
    proposed = {_identity(row["signal_spec"]) for row in candidates}
    # Prefer an already selected control. If none fits, reuse a fresh signal,
    # spacing and TP from this round with BOTH reviewed sizing rules.
    ordered = sorted(candidates, key=lambda row: not row["signal_spec"].endswith("@" + a))
    for row in ordered:
        original = row["signal_spec"]
        if original.count("@") != 3:
            continue
        prefix = original.rsplit("@", 1)[0]
        control, challenger = prefix + "@" + a, prefix + "@" + b
        if {_identity(control), _identity(challenger)} & seen:
            continue
        if _identity(challenger) in proposed or (original != control and _identity(control) in proposed):
            continue

        # Keep the parent's ML prediction only if the entire spec is unchanged.
        pair = {
            "pair_id": _digest([CONTRACT_SHA256, control, challenger]),
            "contract_sha256": CONTRACT_SHA256,
            "parent_proposal_id": contract["parent_proposal_id"],
            "axis": contract["axis"],
            "control": control,
            "challenger": challenger,
            "probe_qty_eth_at_half_inventory": witness,
            "forward_status": "unverified",
        }
        arms = []
        for role, spec in (("control", control), ("challenger", challenger)):
            arm = dict(row) if original == spec else {"signal_spec": spec, "tags": ["beta_mining"]}
            arm["quanta"] = {**pair, "role": role}
            arm["tags"] = [*arm.get("tags", []), "quanta_brain", "quanta_" + role]
            arm["hypothesis"] = (
                f"Quanta {role} {pair['pair_id'][:8]} · size.power 1.15 vs 1.30. "
                "Test for higher net closed cashflow or lower max DD without worsening the other or MTM. "
                "Same signal, spacing, TP, benchmark and costs. Historical only. "
                + arm.get("hypothesis", "")
            ).strip()
            arms.append(arm)
        rest = [dict(item) for item in candidates if item is not row]
        return arms + rest[:len(candidates) - 2]
    return candidates
