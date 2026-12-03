# Signal-only change

## Independent Solution
Owner clarified: change only the signal to B-206; the owner will adjust remaining settings. Replace `tf15m:spring_hooke_45_-0.5_0.6` with `tf5m:spring_hooke_45_-0.5_0.6`. Show B-206 signal / Hooke spring 5m in product text, with existing grid/TP settings still accurate.

## Evidence
Frozen source: `beta_mining/models/beta_206_tf5m_spring_hooke_45_0_5_0_6_atr_60_4_5_0_35_1_40_net_d/spec.json`, `signal_name`. Existing ownership namespace Z1B218 must remain unchanged for existing lots. Read-only local state at 2026-12-03T12:15:30Z showed active B-218 signal and 0.199 ETH managed exposure; no live mutations authorized or performed by this workflow.

## Verification
Root independently passed 16 offline tests; independent review PASS; git diff --check passed. Commands: targeted `python -m unittest discover -s python/tests -p test_live_z1*.py -v`, `git diff --check`, OVCA validate-brief/verify-stream, independent review and required hosted CI if published. Use separate temporary ledgers and mock exchange only.

## Negative Results
Initial suite had one error from a mismatched fake secret in the new login test. Existing 13 tests passed. Fixed the fixture, then independently reran all three new tests successfully; final evidence is tests.log plus signal-tests-final.log. No production fix was needed.

No full B-206 ATR/size/net-dynamic-TP port: explicitly outside clarified scope. No live strategy activation or process restart is part of code validation.

## Lessons Learned
Signal selection and full model deployment are different scopes. Preserve order ownership and user-controlled settings when only changing the signal timeframe.
