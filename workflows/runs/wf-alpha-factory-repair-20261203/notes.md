# Alpha factory repair

## Independent Solution

Correct the undefined selector on the scheduled `--require-gate-pass` path; align Alpha-only versioned watchdog dispatch and round completion. Keep the existing brief scope and preserve Beta, digest, and trading behavior. The ordered continuation steps are in `plan.md`.

Actual actors: `/root` coordinates, independently verifies, and counterchecks the review; `/root/fix_alpha_cli` implements the CLI and final watchdog corrections; `/root/review_scheduler` independently reviews; `/root/inspect_recent_work` maintains this evidence packet. `brief.json` now maps these roles to the actual current agent identifiers without changing authority or writable scope.

## Evidence

- Historical packet evidence: GitHub run `47074155791`, job `144140935683`, failed with `NameError` at `scripts/alpha_mining.py:192`. The inherited note reported that the latest 12 queried runs on 2026-12-03 failed. These remote observations have not been independently re-fetched in this continuation.
- Current baseline: `regression-before.log` records two tests and two actual `NameError: name 'select_next_alpha_batch' is not defined` failures at line 192. The root ran `python -m unittest discover -s python/tests -p test_alpha_mining.py -k TestAlphaPassQuotaCLI -v` with `TEMP=TMP=E:\Katherine_Local_PC\test-tmp`, `PYTHONUTF8=1`; exit 1.
- Current packet lineage: root validated the existing brief and initialized `intake_accepted` followed by `coordinator_dispatched` using the existing `alpha-ovca` CLI, reporting exit 0. No historical completion events were invented.
- Current policy check: `alpha-ovca policy-version config/governance/admission_policy.json` returned `valid: true`, `accept_mode: observe`, and policy hash `sha256:1c8847163051455592f4db0714c5a352cb099d57e3c2698421d8a28289dfe78d`. A justified proactive inferred mandate is not applicable; see `mandate-assessment.json`.

## Repair and Review Iterations

- CLI: after the selector correction, the solver found a second defect: `AlphaResult` metrics were read as attributes rather than from the metrics mapping. Both corrections are implemented; the solver, reviewer, and root each reported nine passing focused tests. Root's current log is `regression-after.log`.
- Watchdog: the initial eleven scheduler tests passed but did not cover choosing between main and open-PR branch batches. Independent review found that choosing solely by raw trial count can omit a recorded round on the other source and dispatch it again. The final repair unions Alpha recorded rounds across both sources and reports `source_ref=main` only when main itself covers the requested target. Five regression cases were added; all sixteen scheduler tests pass in the final root run.
- Final independent review by `/root/review_scheduler`: PASS for the bounded local repair. The reviewer reported checking 192 combinations of main rounds, branch rounds, and target rounds, with correct next-round selection, correct main completion attribution, and zero remote writes in the offline checks. The earlier cross-source finding is resolved. Root concurred with the scoped result and retained the limitations below.
- Review also identified preexisting ambiguous PR-list and reviewer-run lookup paths: PR-list errors are treated as no open PR, and reviewer-activity errors can leave the active flag false. These inherited paths can still permit dispatch and remain outside the bounded repair. The new strict guards cover Alpha batch reads and mining-workflow activity reads; they do not establish a global fail-closed guarantee.

## Verification

Current root verification used the temporary-directory environment documented in `plan.md`:

| Command | Observed result | Evidence |
| --- | --- | --- |
| `python -m unittest discover -s python/tests -p test_alpha_mining.py -v` | 9 tests passed, exit 0; includes both original regressions | `regression-after.log` |
| `python -m unittest discover -s python/tests -p test_alpha_daily_scheduler.py -v` | 16 tests passed, exit 0, after final scheduler correction | `scheduler-tests.log` |
| `git diff --check` | Exit 0 | Root tool output |
| `python -m unittest discover -s python/tests -v` | **FAILED**: 122 tests in 72.384 seconds, 1 failure and 6 errors; exit 1; ran before the final scheduler-only correction | `unittest-full.log` |

The broader failures are three `fcntl` import errors (`admission`, `brain_memory`, `vault_storage`), one parquet cleanup `WinError 32` file lock, two `OvcaBridge` lookups expecting the extensionless `alpha-ovca` binary, and one sync-skills subprocess return-code failure whose cause has not been established. These are diagnostic failures, not passed checks. The final scoped result is **25 passing tests**, not a passing full suite.

Final packet validation by `/root/inspect_recent_work`, after root approved the actual review and audit outcomes: `alpha-ovca validate-brief` exited 0; all five closing events were appended sequentially with `alpha-ovca append-event`, each exiting 0; `alpha-ovca verify-stream events.json --brief brief.json` exited 0 with phase `completed`, 7 events, 5 evidence entries, outcome `passed`, and final response present. The `passed` outcome is expressly limited to the bounded local repair; the failed broad suite and deployment limitations remain separate referenced evidence. `git diff --check` also exited 0.

The earlier `E:\Katherine_Local_PC\alpha-repair-unittest.log` records 122 tests with 51 errors. Many errors concern sandbox temporary-directory permissions; some module imports fail because `fcntl` is unavailable on Windows. Its eleven scheduler tests passed, but that is historical evidence only and does not verify the current final source.

## Negative Results

- Historical packet note: sandbox credential access failed; authenticated GitHub read succeeded after escalation; the job-log redirect required removing Authorization on the signed storage URL. No credentials are recorded here.
- The first broad local run could not establish CLI correctness because temporary-directory access failed before exercising the relevant path.
- `AuthorizationMandate` inferred admission requires matched proactive rules and `accept_mode=auto`; neither condition is met for this owner-directed continuation. No rule, requester identity, or conversation identifier was invented, and governance policy was not changed.

## Lessons Learned

Exercise the exact scheduled `--require-gate-pass` path. Raw trials are not passing-quota completion evidence. Distinguish an unavailable API read from a successfully read empty result, and distinguish local regression success from hosted recovery.

## Deployment and Remaining Decision

The deployed `E:\Katherine_Local_PC\automation\alpha_daily_scheduler.py` remains unchanged; root inspected its hash and confirmed it differs from the versioned candidate. No commit, push, merge, deployment, or hosted workflow dispatch was performed. Publication/deployment remains held for owner approval of the concrete repair. Current hosted recovery is unknown.

Outcome: **Bounded local repair complete; awaiting owner decision for publication/deployment; full suite not passing; no live recovery claimed.**
