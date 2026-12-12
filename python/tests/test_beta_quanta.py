"""Quanta export and candidate invariants. No market data or order path."""
from __future__ import annotations

from copy import deepcopy
from pathlib import Path
import sys
import unittest
from unittest.mock import patch

ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT / "python"))

from alpha_mining.research import beta_quanta as qb  # noqa: E402
from alpha_mining.research.beta_dashboard import _quanta_prefix  # noqa: E402


def row(n: int, size: str = "size_prog_0.015_0.05") -> dict:
    return {"signal_spec": f"tf5m:ema_{n}_55@fixed_0.2@net_fixed_1.0@{size}",
            "tags": ["ml_surrogate"], "ml_surrogate": {"p_pass": 0.125}}


class QuantaTests(unittest.TestCase):
    def setUp(self):
        self.policy = deepcopy(qb.DAILY_CONTRAST)
        self.original = [row(11, "size_fixed_0.03"), row(12), row(13)]

    def test_prefers_existing_control_and_never_forges_prediction(self):
        before = deepcopy(self.original)
        out = qb.match_daily_pair(self.original, set(), self.policy)
        self.assertEqual(self.original, before)
        self.assertEqual(len(out), len(before))
        a, b, other = out
        self.assertEqual(a["signal_spec"], before[1]["signal_spec"])
        self.assertEqual(a["ml_surrogate"], before[1]["ml_surrogate"])
        self.assertEqual(b["signal_spec"], a["signal_spec"] + "_1.30")
        self.assertEqual(a["quanta"]["probe_qty_eth_at_half_inventory"], ["0.030", "0.029"])
        self.assertEqual(a["quanta"]["role"], "control")
        self.assertEqual(b["quanta"], {**a["quanta"], "role": "challenger"})
        self.assertNotIn("ml_surrogate", b)
        self.assertNotIn("ml_surrogate", b["tags"])
        self.assertEqual(other, before[0])
        self.assertEqual(out, qb.match_daily_pair(self.original, set(), self.policy))

    def test_new_prefix_has_two_fresh_arms_without_ml_prediction(self):
        rows = [row(i, "size_fixed_0.03") for i in range(10, 70)]
        out = qb.match_daily_pair(rows, set(), self.policy)
        self.assertEqual(len({entry["signal_spec"] for entry in out}), 60)
        self.assertEqual(len(out), 60)
        self.assertFalse(any("ml_surrogate" in arm for arm in out[:2]))
        self.assertEqual(out[0]["signal_spec"], row(10)["signal_spec"])
        second = qb.match_daily_pair(rows, {out[1]["signal_spec"]}, self.policy)
        self.assertNotEqual(out[0]["quanta"]["pair_id"], second[0]["quanta"]["pair_id"])

    def test_prior_specs_including_equivalent_spelling_and_in_batch_collision(self):
        rows = [row(12), row(13)]
        prior = {rows[0]["signal_spec"] + "_1.1500", rows[1]["signal_spec"] + "_1.3"}
        self.assertEqual(rows, qb.match_daily_pair(rows, prior, self.policy))
        collision = [row(12), row(12, "size_prog_0.015_0.05_1.3")]
        self.assertEqual(collision, qb.match_daily_pair(collision, set(), self.policy))

    def test_drift_too_few_slots_or_indistinguishable_sizes_keep_native_batch(self):
        for key in self.policy:
            policy = dict(self.policy)
            del policy[key]
            self.assertEqual(self.original, qb.match_daily_pair(self.original, set(), policy))
        for count in (0, 1):
            rows = self.original[:count]
            self.assertEqual(rows, qb.match_daily_pair(rows, set(), self.policy))
        with patch.object(qb, "_size_witness", return_value=[]):
            self.assertEqual(self.original, qb.match_daily_pair(self.original, set(), self.policy))

    def test_label_rejects_malformed_fields(self):
        for value in [None, {}, "text", {"role": "control", "pair_id": "<script>"},
                      {"role": "other", "pair_id": "0" * 64}]:
            self.assertEqual("", _quanta_prefix({"quanta": value}))
