The Beta dashboard already applied a 70% activity gate, but its controls and measured activity were hidden, and an activity rejection could be labeled as a cashflow failure. This change exposes synchronized Activity controls in ranking and Top 9, displays measured activity or a clearly labeled legacy proxy, and reports the actual rejection reason. Reset retains the existing 70% default, and the frontend follows the backend's existing legacy exception.

All 11 dated Beta dashboard templates were refreshed while preserving each original page's embedded research data and adding only `default_min_active_pct: 70.0`. All 1,060 non-HTML research files are unchanged. This avoids replacing historical values with the current store's latest series. Mining/backtest policy, source metrics, and the default threshold are unchanged.

Root independently passed all 21 Beta tests, including emitted-JavaScript boundary, rejection-reason, legacy-parity, and control synchronization checks. Local browser checks verified ranking/Top 9 synchronization, changed thresholds, reset, Activity rejection badges, December 2 navigation and proxy labels, and December 3 selection. The inspected browser error log was empty. Archive payload preservation is recorded in `regeneration-check.json`. Final independent source review passed with no blocking finding; the local preparation packet validates as completed. Required hosted CI, merge, and published UI verification remain pending.

```text
AGENT_ACK
mission_id: beta-activity-gate-ui
task_id: wf-beta-activity-ui-20261203
assignment_id: fix/beta-activity-gate-ui-20261203
phase_id: local-preparation-complete
agent_id: /root
ovca_role: coordinator
actual_provider_runtime: Codex Work Mode; PowerShell on Windows
actual_model_id_version: UNKNOWN (not exposed by runtime)
tools_environment:
  host: DESKTOP-LNAQU0I
  secondary_nodes: UNKNOWN / NOT_CONNECTED
  python: Python 3.13.9
  rust: rustc 1.94.0 (4a4ef493e 2026-03-02); cargo 1.94.0 (85eff7c80 2026-01-15)
  git: git version 2.52.0.windows.1
  gh: unavailable; GitHub connector is available; local Git credential API identity previously verified by root as nattawatpuntachot52
mutation_boundary: python/alpha_mining/research/beta_dashboard.py; python/tests/test_beta_activity_gate.py; 11 beta_mining/daily/*/dashboard.html files; workflows/runs/wf-beta-activity-ui-20261203/; feature branch. Existing test_beta_mining.py is unchanged.
verification_summary: Root independently passed 21 Beta tests, verified local controls/reasons/reset/date navigation in the browser, observed an empty browser error log, and confirmed original research payloads plus 1060 non-HTML files unchanged after refreshing 11 dated pages. Final independent review passed; seven-event local preparation packet validates as completed. Required hosted CI, merge, and published UI verification remain pending.
```

Solver: `/root/inspect_beta_navigation`. Final independent reviewer: `/root/fix_pages_trigger`; initial review: `/root/publication_review`. Evidence delegate: `/root/inspect_recent_work`. The final reviewer inspected source and coverage without repeating root's test execution.
