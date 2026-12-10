"""Offline regression coverage for the local Alpha/Beta zero-error watchdog contract."""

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
    return {
        "model_count": count,
        "rounds": rounds,
        "models": [
            {"round_no": r, "symbol": "ETHUSDT", "oos_return_pct": -1}
            for r in rounds
            for _ in range(count // max(1, len(rounds)))
        ],
    }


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

    def test_repo_points_to_writetime_research_lab(self):
        self.assertEqual(scheduler.ALPHA_REPO, "nattawatpuntachot52/writetime-research-lab")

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

    def test_beta_dispatch_uses_10_batch_size_and_2024_2026_epoch(self):
        result, call = self.run_guard(None, target=1, kind="beta", dry_run=False)
        self.assertEqual(result["action"], "dispatched")
        inputs = call.args[3]["inputs"]
        self.assertEqual(inputs["batch_size"], "10")
        self.assertEqual(inputs["start_date"], "2024-01-01")
        self.assertEqual(inputs["end_date"], "2026-11-30")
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
        result, _ = self.run_guard(batch([1], 240), target=3, branch_doc=batch([1, 2], 60))
        self.assertEqual(result["action"], "would_dispatch")
        self.assertEqual(result["next_round"], 3)

    def test_fewer_main_trials_still_prove_all_rounds_recorded(self):
        result, call = self.run_guard(batch([1, 2, 3], 90), target=3, dry_run=False, branch_doc=batch([1], 240))
        self.assertEqual(result["action"], "skipped_rounds_recorded")
        self.assertEqual(result["existing_rounds"], [1, 2, 3])
        self.assertEqual(result["source_ref"], "main")
        self.assertIsNone(call)

    def test_complementary_snapshots_do_not_claim_main_completion(self):
        result, call = self.run_guard(batch([1, 3], 240), target=3, dry_run=False, branch_doc=batch([2], 30))
        self.assertEqual(result["action"], "skipped_rounds_recorded")
        self.assertEqual(result["existing_rounds"], [1, 2, 3])
        self.assertNotEqual(result["source_ref"], "main")
        self.assertIsNone(call)

    def test_branch_completion_does_not_claim_rounds_merged(self):
        result, call = self.run_guard(batch([1], 240), target=2, dry_run=False, branch_doc=batch([1, 2], 60))
        self.assertEqual(result["action"], "skipped_rounds_recorded")
        self.assertNotEqual(result["source_ref"], "main")
        self.assertIsNone(call)

    def test_beta_snapshot_selection_respects_3_round_30_model_quota(self):
        result, call = self.run_guard(batch([1], 30), target=4, kind="beta", dry_run=False, branch_doc=batch([1, 2], 10))
        self.assertEqual(result["action"], "skipped_target_reached")
        self.assertEqual(result["target_round"], 3)
        self.assertEqual(result["existing_rounds"], [1])
        self.assertEqual(result["source_ref"], "main")
        self.assertIsNone(call)

    def test_beta_5_model_partial_round_does_not_satisfy_2_round_20_model_target(self):
        result, _ = self.run_guard(batch([1], 5), target=2, kind="beta", dry_run=True)
        self.assertEqual(result["action"], "would_dispatch")
        self.assertEqual(result["next_round"], 2)

    def test_grace_window_before_cron_reconciles_without_preempting(self):
        result, call = self.run_guard(None, target=0, kind="beta", dry_run=False)
        self.assertEqual(result["action"], "skipped_waiting_for_scheduled_window")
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

    def test_strict_batch_read_distinguishes_missing_from_api_error_and_supports_gt_1mb_blob(self):
        with patch.object(scheduler, "gh_get", return_value=(404, None)):
            self.assertIsNone(scheduler.gh_get_json_file("r", "p", "main", "unused", strict=True))
        for status, data in [
            (403, None),
            (500, None),
            (200, {"content": "bad"}),
            (200, {"content": base64.b64encode(b"{}").decode()}),
        ]:
            with self.subTest(status=status, data=data), patch.object(scheduler, "gh_get", return_value=(status, data)):
                with self.assertRaises(RuntimeError):
                    scheduler.gh_get_json_file("r", "p", "main", "unused", strict=True)

        # >1 MB file on /contents/ returns empty content + blob sha -> falls back cleanly to /git/blobs/{sha}
        large_doc = batch([1, 2, 3], count=468)
        encoded_blob = base64.b64encode(json.dumps(large_doc).encode("utf-8")).decode("ascii")
        responses = [
            (200, {"sha": "abc123blob", "size": 1450000, "encoding": "none", "content": ""}),
            (200, {"sha": "abc123blob", "encoding": "base64", "content": encoded_blob}),
        ]
        with patch.object(scheduler, "gh_get", side_effect=responses) as get_mock:
            loaded = scheduler.gh_get_json_file("r", "p", "main", "unused", strict=True)
            self.assertEqual(loaded["model_count"], 468)
            self.assertEqual(get_mock.call_count, 2)
            self.assertIn("/git/blobs/abc123blob", get_mock.call_args_list[1].args[0])

    def test_reconcile_approves_action_required_workflow_without_closing_pr(self):
        branch = "bot/daily-alpha-mining-2026-12-10"
        pr_obj = {
            "number": 173,
            "head": {"sha": "deadbeef", "ref": branch},
            "base": {"ref": "main"},
            "user": {"login": "github-actions[bot]"},
        }
        get_responses = [
            (200, [{"number": 173}]),
            (200, pr_obj),
            (200, {"total_count": 0, "check_runs": []}),
            (200, {"workflow_runs": [{"id": 99901, "status": "action_required"}]}),
        ]
        with patch.object(scheduler, "gh_get", side_effect=get_responses), \
             patch.object(scheduler, "gh_request", return_value=(201, "{}")) as req_mock:
            res = scheduler.reconcile_and_merge_bot_pr("tok", branch, "alpha_mining", dry_run=False)
            self.assertEqual(res["ci_action"], "approved_pending_workflow_runs")
            self.assertEqual(res["run_ids"], [99901])
            req_mock.assert_called_once()
            self.assertEqual(req_mock.call_args.args[0], "POST")
            self.assertIn("/actions/runs/99901/approve", req_mock.call_args.args[1])

    def test_reconcile_blocks_untrusted_author_before_waking_ci(self):
        branch = "bot/daily-alpha-mining-2026-12-10"
        pr_obj = {
            "number": 173,
            "head": {"sha": "deadbeef", "ref": branch},
            "base": {"ref": "main"},
            "user": {"login": "stranger-user"},
        }
        with patch.object(scheduler, "gh_get", side_effect=[(200, [{"number": 173}]), (200, pr_obj)]), \
             patch.object(scheduler, "gh_request") as req_mock:
            res = scheduler.reconcile_and_merge_bot_pr("tok", branch, "alpha_mining", dry_run=False)
            self.assertEqual(res["ci_action"], "skipped_auto_merge_untrusted_pr_meta")
            req_mock.assert_not_called()

    def test_alpha_and_beta_hour_and_grace_minute_boundaries(self):
        self.assertEqual(
            [scheduler.resolve_target_round_by_hour(h, "alpha") for h in (6, 7, 11, 13, 15, 19, 23)],
            [0, 1, 1, 2, 2, 3, 3],
        )
        self.assertEqual(
            [scheduler.resolve_target_round_by_hour(h, "beta") for h in (6, 7, 11, 13, 15, 19, 23)],
            [0, 1, 1, 2, 2, 3, 3],
        )
        # At 07:15 ICT, neither Alpha (grace 07:20) nor Beta (grace 07:35) preempts native cron
        self.assertEqual(scheduler.resolve_target_round_by_hour(7, "alpha", 15), 0)
        self.assertEqual(scheduler.resolve_target_round_by_hour(7, "beta", 15), 0)
        # At 07:35 ICT, both Alpha and Beta target Round 1
        self.assertEqual(scheduler.resolve_target_round_by_hour(7, "alpha", 35), 1)
        self.assertEqual(scheduler.resolve_target_round_by_hour(7, "beta", 35), 1)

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
            clock.now.return_value = datetime(2026, 12, 3, 15, 40, tzinfo=scheduler.ICT)
            self.assertEqual(scheduler.main(), 1)
            self.assertEqual([c.args[1] for c in guard.call_args_list], ["alpha", "beta"])
            digest.assert_called_once()
            self.assertEqual(log.call_args.args[0]["status"], "error")
            self.assertEqual(log.call_args.args[0]["results"][0]["action"], "blocked_state_unavailable")


if __name__ == "__main__":
    unittest.main()
