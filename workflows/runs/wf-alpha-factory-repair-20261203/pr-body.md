Scheduled Alpha runs with `--require-gate-pass` fail before mining because the CLI calls an undefined selector, then accesses gate metrics as attributes that `AlphaResult` does not expose. Use the existing queue selector and metrics mapping so passes and rejected trials are recorded with the existing per-symbol quota and attempt cap.

Version the local watchdog with the current three-asset, three-round Alpha contract. Derive attempted rounds from recorded rows across main and the open batch branch, avoiding repeated or skipped rounds caused by raw trial counts. Preserve Beta scheduling and digest behavior.

Validation:
- Offline Alpha CLI and scheduler suite: **25/25 passed** on the final local source. Independent review passed; cross-source round selection was also checked across 192 combinations.
- The two original regressions reproduced the NameError before correction. New cross-source tests reproduced the scheduler issue before correction.
- Broad Windows diagnostic run: **122 tests, 1 failure and 6 errors** before the final scheduler-only correction. Three missing `fcntl` imports, two extensionless executable lookups, one parquet file-lock cleanup error, and one sync-skills subprocess failure remain outside this patch. A green full suite is not claimed locally; hosted CI is required before merge.
- `git diff --check` and conditioned workflow validation passed.

Scope is limited to the CLI, versioned watchdog, tests, and repair evidence. The installed local watchdog has not yet been replaced. Hosted recovery is not claimed. Existing PR-list/reviewer-run API failure behavior is unchanged; only the new strict Alpha batch/activity reads block on unavailable state.

Owner authorized push/merge on 2026-12-03. Evidence: `workflows/runs/wf-alpha-factory-repair-20261203/`.

```text
AGENT_ACK
mission_id: alpha-factory-repair
task_id: wf-alpha-factory-repair-20261203
assignment_id: fix/alpha-factory-gate-pass-20261203
phase_id: publication-and-merge
agent_id: /root
ovca_role: coordinator
actual_provider_runtime: Codex Work Mode; PowerShell on Windows
actual_model_id_version: UNKNOWN (not exposed by runtime)
tools_environment:
  host: DESKTOP-LNAQU0I
  secondary_nodes: UNKNOWN / NOT_CONNECTED
  python: Python 3.13.9 locally; hosted CI targets Python 3.11 on Ubuntu
  rust: rustc 1.94.0; cargo 1.94.0
  git: git version 2.52.0.windows.1
  gh: unavailable; local Git credential API identity verified as nattawatpuntachot52
mutation_boundary: four scoped CLI/watchdog source and test files plus workflows/runs/wf-alpha-factory-repair-20261203/; no governance, secrets, trading logic, or result datasets
verification_summary: 25 scoped tests passed; independent review passed; broad Windows diagnostic failed with 1 failure and 6 errors; required hosted CI and semantic audit must pass before merge; no hosted recovery claimed
```
