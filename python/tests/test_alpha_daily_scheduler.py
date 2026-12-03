"""Offline regression coverage for the local Alpha watchdog contract."""
import base64
import importlib.util
import json
from pathlib import Path
import unittest
from unittest.mock import patch


SCRIPT = Path(__file__).resolve().parents[2] / "scripts" / "alpha_daily_scheduler.py"
SPEC = importlib.util.spec_from_file_location("alpha_daily_watchdog", SCRIPT)
scheduler = importlib.util.module_from_spec(SPEC)
SPEC.loader.exec_module(scheduler)


def batch(rounds, count=240):
    return {"model_count": count, "rounds": rounds,
            "models": [{"round_no": r, "symbol": "ETHUSDT", "oos_return_pct": -1}
                       for r in rounds for _ in range(count // max(1, len(rounds)))]}


class TestAlphaWatchdog(unittest.TestCase):
    def run_guard(self, doc, target=2, kind="alpha", runs=None, dry_run=True, branch_doc=None):
        def read_batch(_repo, _path, ref, _token, **_kwargs):
            return doc if ref == "main" else branch_doc

        with patch.object(scheduler, "reconcile_and_merge_bot_pr", return_value={} if branch_doc is not None else None), \
             patch.object(scheduler, "gh_get_json_file", side_effect=read_batch), \
             patch.object(scheduler, "gh_get", return_value=(200, {"workflow_runs": runs or []})), \
             patch.object(scheduler, "gh_request", return_value=(204, "")) as request:
            result = scheduler.ensure_factory_round("unused", kind, "2026-12-03", target, dry_run=dry_run)
            return result, request.call_args

    def test_rejected_trial_count_does_not_skip_next_alpha_round(self):
        result, _ = self.run_guard(batch([1], count=240))
        self.assertEqual(result["action"], "would_dispatch")
        self.assertEqual(result["next_round"], 2)

    def test_alpha_dispatch_all_assets_and_current_quota(self):
        result, call = self.run_guard(None, target=1, dry_run=False)
        self.assertEqual(result["action"], "dispatched")
        inputs = call.args[3]["inputs"]
        self.assertEqual(inputs["symbols"], "XAUUSD,ETHUSDT,NASDAQ")
        self.assertEqual(inputs["per_symbol"], "10")
        self.assertEqual(inputs["round"], "1")

    def test_alpha_three_round_cap_reports_attempts_not_pass_quota(self):
        result, call = self.run_guard(batch([1, 2, 3]), target=4, dry_run=False)
        self.assertEqual(result["action"], "skipped_rounds_recorded")
        self.assertEqual(result["target_round"], 3)
        self.assertIsNone(call)

    def test_noncontiguous_rounds_fill_first_missing(self):
        result, _ = self.run_guard(batch([1, 3]), target=3)
        self.assertEqual(result["next_round"], 2)

    def test_no_round_tags_does_not_invent_completed_round(self):
        result, _ = self.run_guard({"model_count": 100, "models": [{"symbol": "ETHUSDT"}]})
        self.assertEqual(result["next_round"], 1)

    def test_fewer_branch_trials_preserve_more_recorded_rounds(self):
        result, _ = self.run_guard(batch([1], 240), target=3,
                                   branch_doc=batch([1, 2], 60))
        self.assertEqual(result["action"], "would_dispatch")
        self.assertEqual(result["next_round"], 3)

    def test_fewer_main_trials_still_prove_all_rounds_recorded(self):
        result, call = self.run_guard(batch([1, 2, 3], 90), target=3, dry_run=False,
                                      branch_doc=batch([1], 240))
        self.assertEqual(result["action"], "skipped_rounds_recorded")
        self.assertEqual(result["existing_rounds"], [1, 2, 3])
        self.assertEqual(result["source_ref"], "main")
        self.assertIsNone(call)

    def test_complementary_snapshots_do_not_claim_main_completion(self):
        result, call = self.run_guard(batch([1, 3], 240), target=3, dry_run=False,
                                      branch_doc=batch([2], 30))
        self.assertEqual(result["action"], "skipped_rounds_recorded")
        self.assertEqual(result["existing_rounds"], [1, 2, 3])
        self.assertNotEqual(result["source_ref"], "main")
        self.assertIsNone(call)

    def test_branch_completion_does_not_claim_rounds_merged(self):
        result, call = self.run_guard(batch([1], 240), target=2, dry_run=False,
                                      branch_doc=batch([1, 2], 60))
        self.assertEqual(result["action"], "skipped_rounds_recorded")
        self.assertNotEqual(result["source_ref"], "main")
        self.assertIsNone(call)

    def test_beta_snapshot_selection_retains_raw_count_behavior(self):
        result, call = self.run_guard(batch([1], 20), target=4, kind="beta", dry_run=False,
                                      branch_doc=batch([1, 2], 10))
        self.assertEqual(result["action"], "skipped_target_reached")
        self.assertEqual(result["existing_rounds"], [1])
        self.assertEqual(result["source_ref"], "main")
        self.assertIsNone(call)

    def test_active_run_suppresses_dispatch(self):
        result, call = self.run_guard(None, runs=[{"id": 12, "status": "queued"}], dry_run=False)
        self.assertEqual(result["action"], "skipped_run_in_progress")
        self.assertIsNone(call)

    def test_unreadable_run_state_never_dispatches(self):
        with patch.object(scheduler, "reconcile_and_merge_bot_pr", return_value=None), \
             patch.object(scheduler, "gh_get_json_file", return_value=None), \
             patch.object(scheduler, "gh_get", return_value=(403, None)), \
             patch.object(scheduler, "gh_request") as request:
            with self.assertRaisesRegex(RuntimeError, "workflow activity"):
                scheduler.ensure_factory_round("unused", "alpha", "2026-12-03", 1)
            request.assert_not_called()

    def test_strict_batch_read_distinguishes_missing_from_api_error(self):
        with patch.object(scheduler, "gh_get", return_value=(404, None)):
            self.assertIsNone(scheduler.gh_get_json_file("r", "p", "main", "unused", strict=True))
        for status, data in [(403, None), (500, None), (200, {"content": "bad"}),
                             (200, {"content": base64.b64encode(b'{}').decode()})]:
            with self.subTest(status=status, data=data), patch.object(scheduler, "gh_get", return_value=(status, data)):
                with self.assertRaises(RuntimeError):
                    scheduler.gh_get_json_file("r", "p", "main", "unused", strict=True)

    def test_beta_count_behavior_unchanged(self):
        result, call = self.run_guard(batch([1], 14), kind="beta", dry_run=False)
        self.assertEqual(result["action"], "skipped_target_reached")
        self.assertIsNone(call)

    def test_alpha_and_beta_hour_boundaries(self):
        self.assertEqual([scheduler.resolve_target_round_by_hour(h, "alpha") for h in (7, 11, 13, 15, 19, 23)],
                         [1, 1, 2, 2, 3, 3])
        self.assertEqual([scheduler.resolve_target_round_by_hour(h) for h in (7, 11, 13, 15, 19, 23)],
                         [1, 2, 2, 3, 4, 4])

    def test_alpha_read_error_does_not_block_beta_or_digest(self):
        def factory(_token, kind, *_args, **_kwargs):
            if kind == "alpha":
                raise RuntimeError("Cannot establish Alpha workflow activity (HTTP 403)")
            return {"target": "daily_beta_mining", "action": "skipped_target_reached", "source_ref": "main"}

        with patch.object(scheduler.sys, "argv", ["scheduler", "--include-digest"]), \
             patch.object(scheduler, "datetime") as clock, \
             patch.object(scheduler, "get_github_token", return_value="unused"), \
             patch.object(scheduler, "ensure_factory_round", side_effect=factory) as guard, \
             patch.object(scheduler, "ensure_hq_proactive_digest", return_value={"action": "skipped_run_completed_today"}) as digest, \
             patch.object(scheduler, "log_event") as log:
            from datetime import datetime
            clock.now.return_value = datetime(2026, 12, 3, 15, 15, tzinfo=scheduler.ICT)
            self.assertEqual(scheduler.main(), 1)
            self.assertEqual([c.args[1] for c in guard.call_args_list], ["alpha", "beta"])
            digest.assert_called_once()
            self.assertEqual(log.call_args.args[0]["status"], "error")
            self.assertEqual(log.call_args.args[0]["results"][0]["action"], "blocked_state_unavailable")


if __name__ == "__main__":
    unittest.main()
