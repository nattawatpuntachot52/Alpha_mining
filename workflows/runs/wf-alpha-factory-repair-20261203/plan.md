# Alpha factory repair continuation plan

Recorded 2026-12-03 after resuming the existing packet. This plan records the current ordering; it does not claim to have existed before the intake or baseline run.

## Objective and boundary

Restore the scheduled Alpha `--require-gate-pass` CLI path and align the versioned local watchdog with the hosted Alpha contract. Preserve Beta, digest, strategy, and trading behavior. The authority and acceptance criteria remain those in `brief.json`; no scope is added here.

The concrete repair must be reviewed before commit, push, merge, hosted workflow dispatch, or replacement of `E:/Katherine_Local_PC/automation/alpha_daily_scheduler.py`. The deployed local scheduler remains unchanged during preparation.

## Ordered steps

1. **Completed:** Read the existing packet and relevant source; validate the brief; initialize the intake and coordinator dispatch events. Root reported exit 0 for the existing `alpha-ovca` validation and event commands.
2. **Completed:** Reproduce the exact gate-pass regression before source correction using a writable temporary directory. `regression-before.log` contains two tests with two `NameError` failures at `scripts/alpha_mining.py:192`.
3. **Completed:** `/root/fix_alpha_cli` completed the bounded CLI and final versioned watchdog corrections. The two CLI defects and review-discovered cross-source round-selection defect are corrected; no unrelated portability source was changed.
4. **Completed:** Root independently verified 9 CLI tests and 16 final scheduler tests, all passing; `git diff --check` exited 0. The broader run failed with 1 failure and 6 errors across 122 tests, before the final scheduler-only correction. All results and limits are recorded in `notes.md`.
5. **Completed:** Final independent review passed the bounded repair, including 192 offline main/branch/target combinations reported by the reviewer. Root audit concurs. Actual actor mappings and seven observed events are recorded. The brief and final conditioned stream validate with exit 0; final phase is `completed`, bounded outcome `passed`. No broad-suite or live-recovery pass is claimed.
6. **Held:** Present the concrete repair and outstanding limitations. Publication, deployment, and remote writes await the required owner decision.

Local implementation and verification steps are complete. No implementation step remains active; publication/deployment is held at step 6 for the owner's decision.

## Inputs, variables, and assumptions

- Inputs: existing brief; historical failure reference GitHub run `47074155791`; CLI and watchdog source; offline regressions; current hosted workflow definition in the repository.
- Variables: batch date, target round, symbols, passing quota, attempted candidates, recorded rounds, and API read outcomes.
- Assumption to check against source: Alpha uses three rounds, each requesting ten passing candidates per symbol for XAUUSD, ETHUSDT, and NASDAQ.
- Unknown: whether the hosted workflow recovers after publication. Offline tests cannot establish this.
- Policy limitation: a proactive inferred `AuthorizationMandate` is not applicable to this owner-directed continuation; see `mandate-assessment.json`.

## Verification commands

Working directory: `E:\Katherine_Local_PC\Alpha_mining`. Before Python commands, set process environment `TEMP=E:\Katherine_Local_PC\test-tmp`, `TMP=E:\Katherine_Local_PC\test-tmp`, and `PYTHONUTF8=1`. These settings address the observed sandbox temporary-directory access problem; they do not modify product behavior.

```powershell
python -m unittest discover -s python/tests -p test_alpha_mining.py -k TestAlphaPassQuotaCLI -v
python -m unittest discover -s python/tests -p test_alpha_mining.py -v
python -m unittest discover -s python/tests -p test_alpha_daily_scheduler.py -v
python -m unittest discover -s python/tests -v
git diff --check
rust/target/debug/alpha-ovca.exe validate-brief workflows/runs/wf-alpha-factory-repair-20261203/brief.json
rust/target/debug/alpha-ovca.exe verify-stream workflows/runs/wf-alpha-factory-repair-20261203/events.json --brief workflows/runs/wf-alpha-factory-repair-20261203/brief.json
```

The first command is the observed failing baseline; the focused module command later passes both cases. Current outcomes for all checks appear in `notes.md`, including final conditioned-stream validation. No Rust product source was changed; the existing Rust CLI validates the workflow packet.

## Acceptance checks

- The baseline failure is reproduced and the same focused regression passes after correction.
- Passing quotas are enforced per symbol, attempted rejects are retained, and the attempt cap terminates zero-pass runs.
- Alpha dispatch includes all three assets, caps at three rounds, fills missing rounds, and never uses raw trial counts as passing-quota proof.
- The new strict Alpha batch and mining-workflow activity reads block mining dispatch when those reads fail. Independent review also documents inherited PR-list and reviewer-run lookup failures that can still permit dispatch; a global fail-closed guarantee is outside this repair.
- Beta and digest behavior remains covered without changing their dispatch contract.
- Current verification, review, limitations, unchanged deployment status, and remaining owner decision are recorded accurately.
