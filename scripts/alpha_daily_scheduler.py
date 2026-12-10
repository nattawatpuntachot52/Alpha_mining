#!/usr/bin/env python3
"""Local watchdog for Alpha (3 rounds), Beta (3 rounds x 10 passing), and Katherine-HQ.

Alpha follows the hosted workflow: 10 passing candidates per asset per round,
XAUUSD/ETHUSDT/NASDAQ, at most 3 rounds. Beta follows the hosted workflow:
10 passing candidates per round on fixed epoch 2024-01-01..2026-11-30, at most
3 rounds. A recorded round may exhaust its attempt budget below quota;
model_count includes rejects and is never completion proof on its own.
Deploy this versioned source to automation/alpha_daily_scheduler.py after tests.

The existing Windows triggers poll at 07:15-08:15, 11:15-12:15,
15:15-16:15, and 19:15-20:15 ICT. Native GitHub crons run at 07:15/13:15/19:15
(Alpha) and 07:30/13:30/19:30 (Beta); a 5-minute grace window lets scheduled
runs start first so the local watchdog never preempts or races them, while
approving pending `action_required` CI workflow runs directly via GitHub API
instead of closing/reopening PRs (which previously left expired red CI runs).

Read-only --dry-run does not dispatch or mutate PRs. Runtime credentials come
from git credential fill and are never written to disk.
"""

from __future__ import annotations

import argparse
import base64
from datetime import datetime, timedelta, timezone
import json
import os
from pathlib import Path
import subprocess
import sys
import time
import urllib.error
import urllib.request

ICT = timezone(timedelta(hours=7))
ALPHA_REPO = "nattawatpuntachot52/writetime-research-lab"
HQ_REPO = "nattawatpuntachot52/Katherine-HQ"
HQ_DIGEST_WORKFLOW = "proactive-digest.yml"
LOG_PATH = Path(r"E:\Katherine_Local_PC\automation\alpha_daily_scheduler.log")

FACTORIES = {
    "alpha": {
        "workflow": "daily-alpha-mining.yml",
        "branch_prefix": "bot/daily-alpha-mining-",
        "store_dir": "alpha_mining",
        "models_per_round": 30,
        "dispatch_inputs": lambda batch_date, target_round: {
            "batch_date": batch_date,
            "per_symbol": "10",
            "symbols": "XAUUSD,ETHUSDT,NASDAQ",
            "round": str(target_round),
            "days": "0",
            "open_pr": True,
        },
    },
    "beta": {
        "workflow": "daily-beta-mining.yml",
        "branch_prefix": "bot/daily-beta-mining-",
        "store_dir": "beta_mining",
        "models_per_round": 10,
        "dispatch_inputs": lambda batch_date, target_round: {
            "batch_date": batch_date,
            "batch_size": "10",
            "round": str(target_round),
            "days": "1000",
            "start_date": "2024-01-01",
            "end_date": "2026-11-30",
            "open_pr": True,
        },
    },
}


def log_event(record: dict) -> None:
    LOG_PATH.parent.mkdir(parents=True, exist_ok=True)
    line = json.dumps(record, ensure_ascii=False)
    print(line)
    with LOG_PATH.open("a", encoding="utf-8") as fp:
        fp.write(line + "\n")


def get_github_token() -> str:
    env = dict(os.environ)
    env["GCM_INTERACTIVE"] = "never"
    proc = subprocess.run(
        ["git", "credential", "fill"],
        input="protocol=https\nhost=github.com\nusername=nattawatpuntachot52\n\n",
        text=True,
        capture_output=True,
        env=env,
        timeout=15,
        check=True,
    )
    for line in proc.stdout.splitlines():
        if line.startswith("password="):
            token = line.split("=", 1)[1].strip()
            if token:
                return token
    raise RuntimeError("No GitHub password/token returned by git credential fill")


def gh_get(url: str, token: str) -> tuple[int, dict | list | None]:
    headers = {
        "User-Agent": "Katherine-HQ-Local-Scheduler",
        "Authorization": f"Bearer {token}",
        "Accept": "application/vnd.github+json",
    }
    req = urllib.request.Request(url, headers=headers, method="GET")
    try:
        with urllib.request.urlopen(req, timeout=20) as resp:
            return resp.status, json.loads(resp.read().decode("utf-8"))
    except urllib.error.HTTPError as e:
        return e.code, None


def gh_request(method: str, url: str, token: str, payload: dict) -> tuple[int, str]:
    headers = {
        "User-Agent": "Katherine-HQ-Local-Scheduler",
        "Authorization": f"Bearer {token}",
        "Accept": "application/vnd.github+json",
        "Content-Type": "application/json",
    }
    data = json.dumps(payload).encode("utf-8")
    req = urllib.request.Request(url, data=data, headers=headers, method=method)
    try:
        with urllib.request.urlopen(req, timeout=20) as resp:
            return resp.status, resp.read().decode("utf-8", errors="replace")
    except urllib.error.HTTPError as e:
        return e.code, e.read().decode("utf-8", errors="replace")


def gh_get_json_file(repo: str, path: str, ref: str, token: str, *, strict: bool = False) -> dict | None:
    status, data = gh_get(
        f"https://api.github.com/repos/{repo}/contents/{path}?ref={ref}",
        token,
    )
    if status == 404:
        return None
    # Files > 1 MB return HTTP 200 on /contents/ with empty `content` and a Git blob `sha`.
    if status == 200 and isinstance(data, dict) and not data.get("content") and data.get("sha"):
        blob_sha = str(data["sha"]).strip()
        status, data = gh_get(
            f"https://api.github.com/repos/{repo}/git/blobs/{blob_sha}",
            token,
        )
    if status != 200 or not isinstance(data, dict) or not data.get("content"):
        if strict:
            raise RuntimeError(f"Cannot read batch state from {ref} (HTTP {status})")
        return None
    try:
        raw = base64.b64decode(data["content"]).decode("utf-8")
        doc = json.loads(raw)
        if strict and (not isinstance(doc, dict) or not isinstance(doc.get("models"), list)):
            raise ValueError("Expected batch object with models list")
        return doc
    except Exception:
        if strict:
            raise RuntimeError(f"Invalid batch state from {ref}") from None
        return None


ALLOWED_BOT_PR_AUTHORS = frozenset({"github-actions[bot]", "app/github-actions"})
REQUIRED_CI_CHECKS = ("rust", "python")
ACTIVE_RUN_STATUSES = frozenset({"queued", "in_progress", "waiting", "requested", "pending"})


def gh_list_pr_files(token: str, pr_num: int) -> list[str] | None:
    files: list[str] = []
    page = 1
    while page <= 10:
        status, data = gh_get(
            f"https://api.github.com/repos/{ALPHA_REPO}/pulls/{pr_num}/files?per_page=100&page={page}",
            token,
        )
        if status != 200 or not isinstance(data, list):
            return None
        for item in data:
            if isinstance(item, dict) and item.get("filename"):
                files.append(str(item["filename"]))
        if len(data) < 100:
            break
        page += 1
    return files


def reconcile_and_merge_bot_pr(
    token: str,
    branch_name: str,
    store_dir: str,
    *,
    dry_run: bool = False,
) -> dict | None:
    p_status, prs = gh_get(
        f"https://api.github.com/repos/{ALPHA_REPO}/pulls?state=open&head=nattawatpuntachot52:{branch_name}",
        token,
    )
    if p_status != 200 or not isinstance(prs, list) or not prs:
        return None
    pr_summary = prs[0]
    pr_num = pr_summary["number"]
    d_status, pr = gh_get(
        f"https://api.github.com/repos/{ALPHA_REPO}/pulls/{pr_num}",
        token,
    )
    if d_status != 200 or not isinstance(pr, dict):
        return {"pr_number": pr_num, "ci_action": "pr_detail_fetch_failed", "http_status": d_status}

    head_sha = pr["head"]["sha"]
    author = ((pr.get("user") or {}).get("login") or "").strip()
    base_ref = ((pr.get("base") or {}).get("ref") or "").strip()
    head_ref = ((pr.get("head") or {}).get("ref") or "").strip()

    # 1. Fail-closed boundary check BEFORE approving workflows, reopening, updating, or merging
    if author not in ALLOWED_BOT_PR_AUTHORS or base_ref != "main" or head_ref != branch_name:
        return {
            "pr_number": pr_num,
            "ci_action": "skipped_auto_merge_untrusted_pr_meta",
            "author": author,
            "base_ref": base_ref,
            "head_ref": head_ref,
        }

    # 2. Wake CI cleanly without leaving expired red `action_required` runs
    cr_status, crs = gh_get(
        f"https://api.github.com/repos/{ALPHA_REPO}/commits/{head_sha}/check-runs",
        token,
    )
    check_runs = (crs or {}).get("check_runs", []) if (cr_status == 200 and isinstance(crs, dict)) else []
    if cr_status == 200 and isinstance(crs, dict) and crs.get("total_count", 0) == 0:
        wr_status, wr_data = gh_get(
            f"https://api.github.com/repos/{ALPHA_REPO}/actions/runs?head_sha={head_sha}&per_page=20",
            token,
        )
        wf_runs = (wr_data or {}).get("workflow_runs", []) if (wr_status == 200 and isinstance(wr_data, dict)) else []
        action_req_runs = [r for r in wf_runs if r.get("status") == "action_required" and r.get("id")]
        if action_req_runs:
            run_ids = [int(r["id"]) for r in action_req_runs]
            if dry_run:
                return {"pr_number": pr_num, "ci_action": "would_approve_pending_workflow_runs", "run_ids": run_ids}
            last_code = 0
            approved_ids: list[int] = []
            for rid in run_ids:
                code, _ = gh_request(
                    "POST",
                    f"https://api.github.com/repos/{ALPHA_REPO}/actions/runs/{rid}/approve",
                    token,
                    {},
                )
                last_code = code
                if code in (200, 201, 202, 204):
                    approved_ids.append(rid)
            if approved_ids:
                return {
                    "pr_number": pr_num,
                    "ci_action": "approved_pending_workflow_runs",
                    "run_ids": approved_ids,
                    "http_status": last_code,
                }

        active_runs = [int(r["id"]) for r in wf_runs if r.get("status") in ACTIVE_RUN_STATUSES and r.get("id")]
        if active_runs:
            return {
                "pr_number": pr_num,
                "ci_action": "waiting_for_active_workflow_run",
                "run_ids": active_runs,
            }

        # Fallback only when zero workflow runs exist for head_sha (e.g. GITHUB_TOKEN synchronize push,
        # where closing/reopening does NOT expire any pending `action_required` run).
        if dry_run:
            return {"pr_number": pr_num, "ci_action": "would_reopen_to_trigger_ci"}
        pr_url = f"https://api.github.com/repos/{ALPHA_REPO}/pulls/{pr_num}"
        gh_request("PATCH", pr_url, token, {"state": "closed"})
        time.sleep(2)
        code, _ = gh_request("PATCH", pr_url, token, {"state": "open"})
        return {"pr_number": pr_num, "ci_action": "reopened_to_trigger_ci", "http_status": code}

    # 3. If GitHub is still computing mergeable_state (right after sibling merge), retry once after 6s
    mergeable_state = str(pr.get("mergeable_state") or "").lower()
    if mergeable_state == "unknown":
        time.sleep(6)
        d2_status, pr2 = gh_get(f"https://api.github.com/repos/{ALPHA_REPO}/pulls/{pr_num}", token)
        if d2_status == 200 and isinstance(pr2, dict):
            pr = pr2
            mergeable_state = str(pr.get("mergeable_state") or "").lower()

    # 3b. If behind main (e.g. sibling factory PR merged first), update branch cleanly so CI + Reviewer Bot re-run
    if mergeable_state == "behind":
        if dry_run:
            return {"pr_number": pr_num, "ci_action": "would_update_branch_behind_main"}
        code, body = gh_request(
            "PUT",
            f"https://api.github.com/repos/{ALPHA_REPO}/pulls/{pr_num}/update-branch",
            token,
            {},
        )
        return {
            "pr_number": pr_num,
            "ci_action": "updated_branch_behind_main" if code in (200, 202) else "update_branch_failed",
            "http_status": code,
            "response": body[:200],
        }

    # 4. Verify required CI checks (rust + python) are green with zero failures/in-progress
    by_name: dict[str, list[tuple[str, str]]] = {}
    for run in check_runs:
        name = str(run.get("name") or "")
        st = str(run.get("status") or "").lower()
        concl = str(run.get("conclusion") or "").lower()
        by_name.setdefault(name, []).append((st, concl))

    ci_ok = True
    for req_name in REQUIRED_CI_CHECKS:
        entries = by_name.get(req_name) or []
        if not entries or not all(st == "completed" and concl == "success" for st, concl in entries):
            ci_ok = False
            break
    if not ci_ok:
        return {
            "pr_number": pr_num,
            "ci_action": "waiting_for_required_ci",
            "check_runs": len(check_runs),
            "mergeable_state": mergeable_state,
        }

    # 5. Verify every changed file is strictly inside store_dir/
    changed_files = gh_list_pr_files(token, pr_num)
    expected_prefix = f"{store_dir}/"
    if not changed_files or int(pr.get("changed_files") or 0) != len(changed_files):
        return {"pr_number": pr_num, "ci_action": "skipped_file_list_incomplete"}
    out_of_scope = [f for f in changed_files if not f.startswith(expected_prefix)]
    if out_of_scope:
        return {
            "pr_number": pr_num,
            "ci_action": "skipped_out_of_scope_files",
            "sample": out_of_scope[:3],
        }

    # 6. Merge only when GitHub reports mergeable & clean (approved by OVCA Reviewer Bot + CI green + up to date)
    if pr.get("mergeable") is True and mergeable_state == "clean":
        if dry_run:
            return {"pr_number": pr_num, "ci_action": "would_auto_merge", "files": len(changed_files)}
        code, body = gh_request(
            "PUT",
            f"https://api.github.com/repos/{ALPHA_REPO}/pulls/{pr_num}/merge",
            token,
            {"merge_method": "merge"},
        )
        if code == 200:
            time.sleep(3)
        return {
            "pr_number": pr_num,
            "ci_action": "auto_merged" if code == 200 else "auto_merge_failed",
            "http_status": code,
            "files": len(changed_files),
            "response": body[:200],
        }

    # 7. If CI is green & scope is clean, but blocked on missing bot approval (e.g. dual-CI race), re-dispatch OVCA Reviewer Bot
    if pr.get("mergeable") is True and mergeable_state == "blocked":
        rev_status, rev_runs = gh_get(
            f"https://api.github.com/repos/{ALPHA_REPO}/actions/workflows/ovca-reviewer-bot.yml/runs?per_page=5",
            token,
        )
        bot_active = False
        if rev_status == 200 and isinstance(rev_runs, dict):
            bot_active = any(
                r.get("status") in ACTIVE_RUN_STATUSES
                for r in rev_runs.get("workflow_runs", [])
            )
        if not bot_active:
            if dry_run:
                return {"pr_number": pr_num, "ci_action": "would_dispatch_reviewer_bot"}
            code, body = gh_request(
                "POST",
                f"https://api.github.com/repos/{ALPHA_REPO}/actions/workflows/ovca-reviewer-bot.yml/dispatches",
                token,
                {"ref": "main", "inputs": {"pr_number": str(pr_num)}},
            )
            return {
                "pr_number": pr_num,
                "ci_action": "dispatched_reviewer_bot" if code == 204 else "dispatch_reviewer_bot_failed",
                "http_status": code,
                "response": body[:200],
            }

    return {
        "pr_number": pr_num,
        "ci_action": "waiting_for_approval_or_mergeable",
        "check_runs": len(check_runs),
        "mergeable": pr.get("mergeable"),
        "mergeable_state": mergeable_state,
    }


def ensure_factory_round(
    token: str,
    kind: str,
    batch_date: str,
    target_round: int,
    *,
    dry_run: bool = False,
) -> dict:
    cfg = FACTORIES[kind]
    target_round = min(target_round, 3)
    workflow = cfg["workflow"]
    branch_name = f"{cfg['branch_prefix']}{batch_date}"
    store_dir = cfg["store_dir"]
    target_models = int(cfg["models_per_round"]) * max(0, target_round)

    # 1. Inspect open PR: approve pending CI run, update branch if behind main, and auto-merge when approved & clean
    pr_ci = reconcile_and_merge_bot_pr(token, branch_name, store_dir, dry_run=dry_run)

    # 1b. Within the 5-minute grace window before native GitHub cron fires, reconcile open PRs only
    if target_round <= 0:
        return {
            "target": f"daily_{kind}_mining",
            "batch_date": batch_date,
            "target_round": 0,
            "action": "skipped_waiting_for_scheduled_window",
            "source_ref": "none",
            "pr_ci": pr_ci,
        }

    # 2. Count models already mined for batch_date on open PR branch OR main
    batch_rel = f"{store_dir}/daily/{batch_date}/batch.json"
    existing_count = 0
    existing_rounds: list[int] = []
    source_ref = "none"

    if pr_ci is not None and pr_ci.get("ci_action") != "auto_merged":
        batch_doc = gh_get_json_file(ALPHA_REPO, batch_rel, branch_name, token, strict=kind == "alpha")
        if isinstance(batch_doc, dict):
            existing_count = int(batch_doc.get("model_count", len(batch_doc.get("models") or [])))
            existing_rounds = batch_rounds(batch_doc, kind)
            source_ref = branch_name

    main_doc = gh_get_json_file(ALPHA_REPO, batch_rel, "main", token, strict=kind == "alpha")
    if isinstance(main_doc, dict):
        main_count = int(main_doc.get("model_count", len(main_doc.get("models") or [])))
        if kind == "alpha":
            # Different snapshots can contain complementary attempted rounds.
            # Raw trial counts cannot determine which snapshot is further along.
            main_rounds = batch_rounds(main_doc, kind)
            branch_rounds = set(existing_rounds)
            existing_rounds = sorted(branch_rounds | set(main_rounds))
            existing_count = max(existing_count, main_count)
            if all(r in main_rounds for r in range(1, target_round + 1)):
                source_ref = "main"
            elif branch_rounds and set(main_rounds) - branch_rounds:
                source_ref = f"{branch_name}+main"
            elif source_ref == "none" and main_rounds:
                source_ref = "main_partial"
        elif main_count >= existing_count and main_count > 0:
            existing_count = main_count
            existing_rounds = batch_rounds(main_doc, kind)
            source_ref = "main"

    reached = (
        all(r in existing_rounds for r in range(1, target_round + 1))
        if kind == "alpha"
        else (existing_count >= target_models or all(r in existing_rounds for r in range(1, target_round + 1)))
    )
    if reached:
        return {
            "target": f"daily_{kind}_mining",
            "batch_date": batch_date,
            "target_round": target_round,
            "action": "skipped_rounds_recorded" if kind == "alpha" else "skipped_target_reached",
            "existing_models": existing_count,
            "existing_rounds": existing_rounds,
            "source_ref": source_ref,
            "pr_ci": pr_ci,
        }

    # 3. Skip if a workflow run is currently active
    r_status, r_data = gh_get(
        f"https://api.github.com/repos/{ALPHA_REPO}/actions/workflows/{workflow}/runs?per_page=10",
        token,
    )
    if kind == "alpha" and (r_status != 200 or not isinstance(r_data, dict) or not isinstance(r_data.get("workflow_runs"), list)):
        raise RuntimeError(f"Cannot establish Alpha workflow activity (HTTP {r_status})")
    if r_status == 200 and isinstance(r_data, dict):
        for run in r_data.get("workflow_runs", []):
            if run.get("status") in ACTIVE_RUN_STATUSES or run.get("status") == "action_required":
                return {
                    "target": f"daily_{kind}_mining",
                    "batch_date": batch_date,
                    "target_round": target_round,
                    "action": "skipped_run_in_progress",
                    "run_id": run.get("id"),
                    "pr_ci": pr_ci,
                }

    missing_rounds = [r for r in range(1, target_round + 1) if r not in existing_rounds]
    next_round = missing_rounds[0] if missing_rounds else (max(existing_rounds) + 1 if existing_rounds else 1)
    if dry_run:
        return {
            "target": f"daily_{kind}_mining",
            "batch_date": batch_date,
            "target_round": target_round,
            "next_round": next_round,
            "existing_models": existing_count,
            "action": "would_dispatch",
            "pr_ci": pr_ci,
        }

    d_url = f"https://api.github.com/repos/{ALPHA_REPO}/actions/workflows/{workflow}/dispatches"
    code, body = gh_request(
        "POST",
        d_url,
        token,
        {"ref": "main", "inputs": cfg["dispatch_inputs"](batch_date, next_round)},
    )
    return {
        "target": f"daily_{kind}_mining",
        "batch_date": batch_date,
        "target_round": target_round,
        "dispatched_round": next_round,
        "action": "dispatched" if code == 204 else "dispatch_failed",
        "http_status": code,
        "response": body[:300],
        "pr_ci": pr_ci,
    }


def ensure_hq_proactive_digest(token: str, batch_date: str, dry_run: bool = False) -> dict:
    r_status, r_data = gh_get(
        f"https://api.github.com/repos/{HQ_REPO}/actions/workflows/{HQ_DIGEST_WORKFLOW}/runs?per_page=10",
        token,
    )
    if r_status == 200 and isinstance(r_data, dict):
        for run in r_data.get("workflow_runs", []):
            status = run.get("status")
            conclusion = run.get("conclusion")
            created_at = run.get("created_at", "")
            if status in ACTIVE_RUN_STATUSES:
                return {
                    "target": "katherine_proactive_digest",
                    "batch_date": batch_date,
                    "action": "skipped_run_in_progress",
                    "run_id": run.get("id"),
                }
            if created_at.startswith(batch_date) and status == "completed" and conclusion == "success":
                return {
                    "target": "katherine_proactive_digest",
                    "batch_date": batch_date,
                    "action": "skipped_run_completed_today",
                    "run_id": run.get("id"),
                }

    if dry_run:
        return {
            "target": "katherine_proactive_digest",
            "batch_date": batch_date,
            "action": "would_dispatch",
        }

    d_url = f"https://api.github.com/repos/{HQ_REPO}/actions/workflows/{HQ_DIGEST_WORKFLOW}/dispatches"
    code, body = gh_request(
        "POST",
        d_url,
        token,
        {"ref": "main", "inputs": {"force_notify": False}},
    )
    return {
        "target": "katherine_proactive_digest",
        "batch_date": batch_date,
        "action": "dispatched" if code == 204 else "dispatch_failed",
        "http_status": code,
        "response": body[:300],
    }


def batch_rounds(doc: dict, kind: str) -> list[int]:
    if kind == "alpha":
        # Rows are persisted even when a gate fails. Their round tags prove an
        # attempt took place, not that its passing-model quota was achieved.
        return sorted({int(m["round_no"]) for m in doc.get("models", []) if m.get("round_no") is not None})
    count = int(doc.get("model_count", len(doc.get("models") or [])))
    return [int(r) for r in (doc.get("rounds") or ([1] if count > 0 else []))]


def resolve_target_round_by_hour(
    hour_ict: int,
    kind: str = "beta",
    minute_ict: int | None = None,
) -> int:
    if minute_ict is None:
        if hour_ict < 7:
            return 0
        return 1 if hour_ict < 13 else 2 if hour_ict < 19 else 3

    hm = (hour_ict, minute_ict)
    if kind == "alpha":
        # Native Alpha crons: 07:15, 13:15, 19:15 ICT -> 5-minute grace window
        if hm < (7, 20):
            return 0
        if hm < (13, 20):
            return 1
        if hm < (19, 20):
            return 2
        return 3

    # Native Beta crons: 07:30, 13:30, 19:30 ICT -> 5-minute grace window
    if hm < (7, 35):
        return 0
    if hm < (13, 35):
        return 1
    if hm < (19, 35):
        return 2
    return 3


def main() -> int:
    parser = argparse.ArgumentParser(
        description="Local Watchdog: Alpha 3 rounds, Beta 3 rounds x 10 passing, and Katherine-HQ"
    )
    parser.add_argument("--date", default="", help="Override batch date YYYY-MM-DD (default: today in Asia/Bangkok)")
    parser.add_argument(
        "--round",
        type=int,
        default=0,
        choices=(0, 1, 2, 3, 4),
        help="Target round (0 = auto by factory schedule; capped at 3)",
    )
    parser.add_argument("--targets", default="alpha,beta", help="Comma-separated factories to check: alpha,beta")
    parser.add_argument("--include-digest", action="store_true", help="Also ensure Katherine-HQ Proactive Digest ran today")
    parser.add_argument("--dry-run", action="store_true", help="Check guards without dispatching")
    args = parser.parse_args()

    now_ict = datetime.now(ICT)
    batch_date = args.date.strip() or now_ict.strftime("%Y-%m-%d")
    target_round = (
        min(args.round, 3)
        if args.round in (1, 2, 3, 4)
        else resolve_target_round_by_hour(now_ict.hour, "beta", now_ict.minute)
    )
    targets = [t.strip().lower() for t in args.targets.split(",") if t.strip().lower() in FACTORIES]

    try:
        token = get_github_token()
        results = []
        for kind in targets:
            factory_round = (
                min(args.round, 3)
                if args.round
                else resolve_target_round_by_hour(now_ict.hour, kind, now_ict.minute)
            )
            try:
                result = ensure_factory_round(token, kind, batch_date, factory_round, dry_run=args.dry_run)
            except Exception as exc:
                if kind != "alpha":
                    raise
                # Alpha's fail-closed reads must not prevent the independent
                # Beta/digest checks from running during the same invocation.
                result = {
                    "target": "daily_alpha_mining",
                    "batch_date": batch_date,
                    "target_round": min(factory_round, 3),
                    "action": "blocked_state_unavailable",
                    "error": str(exc),
                }
            results.append(result)
        if args.include_digest:
            all_merged_for_round = bool(results) and all(
                r.get("action") in ("skipped_target_reached", "skipped_rounds_recorded") and r.get("source_ref") == "main"
                for r in results
            )
            if now_ict.hour >= 8 or all_merged_for_round:
                results.append(ensure_hq_proactive_digest(token, batch_date, dry_run=args.dry_run))
            else:
                results.append(
                    {
                        "target": "katherine_proactive_digest",
                        "batch_date": batch_date,
                        "action": "deferred_until_round1_merged_or_0800_ict",
                    }
                )
        blocked = any(r.get("action") == "blocked_state_unavailable" for r in results)
        log_event(
            {
                "timestamp_ict": now_ict.isoformat(),
                "target_round": target_round,
                "status": "error" if blocked else "ok",
                "results": results,
            }
        )
        return 1 if blocked else 0
    except Exception as exc:
        log_event(
            {
                "timestamp_ict": now_ict.isoformat(),
                "target_round": target_round,
                "status": "error",
                "error": str(exc),
            }
        )
        return 1


if __name__ == "__main__":
    sys.exit(main())
