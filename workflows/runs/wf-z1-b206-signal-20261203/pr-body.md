Plan Z1 now uses the exact B-206 Hooke spring five-minute signal (`tf5m:spring_hooke_45_-0.5_0.6`) in place of its fifteen-minute signal, per the owner's explicit signal-only scope. UI and launcher identify B-206 **signal**, and the dashboard displays the effective signal specification.

All spacing, TP, sizing, symbol, zone, position cap and order ownership defaults are unchanged, including the existing `Z1B218` namespace used by open lots. This does not implement the complete B-206 ATR/dynamic-TP/constant-USD research model. The active bot process, runtime ledger and exchange orders were not modified.

Root independently passed 16 offline live_z1 tests, including catalog matching, unchanged defaults, login overrides, manual five-minute candle parity and existing lifecycle/restart/ownership/HTTP/JavaScript checks. Independent source review passed; git diff --check passed. Hosted CI is pending. Activation requires the user's own restart and login.

```text
AGENT_ACK
mission_id: z1-b206-signal
task_id: wf-z1-b206-signal-20261203
assignment_id: fix/z1-b206-signal-20261203
phase_id: local-preparation-complete
agent_id: /root
ovca_role: coordinator
actual_provider_runtime: Codex Work Mode; PowerShell on Windows
actual_model_id_version: UNKNOWN (not exposed by runtime)
tools_environment:
  host: DESKTOP-LNAQU0I
  secondary_nodes: UNKNOWN / NOT_CONNECTED
  python: Python 3.13.9
  rust: existing alpha-ovca.exe; runtime version not re-queried
  git: git version 2.52.0.windows.1
  gh: unavailable; GitHub connector and native Git credential API
mutation_boundary: signal-only engine/web/launcher changes, new tests and workflow packet on feature branch; no live process or exchange mutations
verification_summary: 16 offline tests passed; independent source review PASS; git diff --check passed; hosted CI pending
```
