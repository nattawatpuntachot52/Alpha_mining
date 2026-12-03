# Beta Activity gate repair

## Independent Solution
Expose the existing activity threshold in both ranking control surfaces and keep the default from the backend ranking rule. Use one gate evaluation for qualification and reasons; mirror existing backend legacy exceptions. Display real activity or an explicitly labeled legacy proxy. Refresh the templates of all dated dashboards while preserving each original HTML's embedded research `PAYLOAD` values; add only the required UI default field. Do not rerun backtests or substitute current-store research values for archived values.

Actual actors: `/root/inspect_beta_navigation` implements the change; `/root` independently verifies and coordinates; `/root/publication_review` supplied the initial review and `/root/fix_pages_trigger` supplied the final independent review; `/root/inspect_recent_work` maintains this packet. The brief records the actual final reviewer. This delegate may edit this packet only and performs no commit, push, merge, hosted dispatch, or source changes.

## Evidence
Current main76e92f3 includes Beta >=70% in backend/workflow and hidden frontend state. UI gate summary and failure chain omit activity. Dec2 live page predates the gate; Dec3 has hidden activity logic. Dec3 has23trials,11 activity rejects. Prior owner authorizes push/merge; current instruction requests implementation.

Root established a baseline covering 11 dated dashboards and SHA-256 hashes for 1,060 non-HTML files. Review found five archived models whose latest stored curves are newer than their archived summary metrics; rebuilding through the existing store path could pair those archived metrics with newer curves. Root therefore preserved each original page's embedded research data and refreshed only its template plus the new UI default field. `regeneration-check.json` confirms all 11 pages refreshed, original payload values preserved, all 1,060 non-HTML files unchanged, and the sole payload addition `default_min_active_pct: 70.0`. Root owns `regenerate_dashboards.py`, `regeneration-check.json`, and `activity-gate-preview.jpg`.

## Review Iterations

- `/root/publication_review` approved the archive-preserving regeneration helper on initial inspection.
- The initial reviewer independently executed emitted JavaScript and found that an inverted comparison in the shared rejection-reason function could admit NaN-producing Activity or drawdown values that the previous UI rejected. Current stored metrics were not implicated. The solver corrected it with fail-closed comparisons and regression coverage. Root's tests, payload invariance, browser checks, and final separate source review passed.
- Solver `/root/inspect_beta_navigation` reports Activity range/numeric controls from 0 to 100 with 0.01 precision on ranking and Top 9, synchronized input/change/reset behavior, default from the existing ranking hard-gate value with 70 fallback, and a shared rejection-reason function. The frontend retains the backend exception `weeks_count <= 0 && closed_trades > 0`, labels measured/proxy/missing activity honestly, and explains the full-backtest measurement. This is implementation evidence, not yet independent verification.
- Solver test results with `PYTHONUTF8=1` and `TEMP=TMP=E:\Katherine_Local_PC\test-tmp`: `python -m unittest discover -s python/tests -p test_beta_activity_gate.py -v` passed 6 tests in 0.465 seconds; `python -m unittest discover -s python/tests -p test_beta_mining.py -v` passed 6 tests in 4.644 seconds; owned-file `git diff --check` was clean. The solver changed only the dashboard renderer and the new activity test file; archive regeneration and data preservation checks belong to root.
- Final independent reviewer `/root/fix_pages_trigger` returned **PASS with no blocking finding** after reviewing 70/custom/zero defaults, shared controls/reset, invalid-value rejection, the shared reasons/pass helper, and the backend legacy exception for valid count values. The reviewer inspected the test coverage without rerunning tests; executed test results remain attributed to root and solver. Root audit concurred.

## Independent Verification

Root independently ran `python -m unittest discover -s python/tests -p 'test_beta*.py' -v`: **21 tests passed in 8.226 seconds**, exit 0; copied evidence `beta-tests.log`. Archive preservation is recorded in `regeneration-check.json` for dates November 23 through December 3 inclusive.

Root also independently compared every original `HEAD` payload key against all 11 regenerated pages: all existing values were deeply equal, only the new 70% default field was added, and every page contains the final invalid-value guard. Existing `python/tests/test_beta_mining.py` is unchanged; the regression file added is `python/tests/test_beta_activity_gate.py`.

Root verified the regenerated local pages in the browser:

| Interaction | Observed result |
| --- | --- |
| December 3 ranking at default Activity 70 | 110 qualified out of 255 |
| Ranking Activity changed to 90 | Top 9 also shows 90; 80 qualified |
| Top 9 Activity changed to 60 | Ranking also shows 60; 121 qualified |
| Reset | Both controls return to 70; 110 qualified |
| December 3, only today's 23 models, other numeric filters relaxed to isolate Activity | 12 qualified out of 23; rejected rows show `Activity < 70%`; reset restores the defaults |
| Previous date navigation to December 2 | Page opens; Activity default 70 and legacy `Wk+` proxy labeling visible |
| Date selector | Latest December 3 is available |

These are root's local browser observations; `activity-gate-preview.jpg` is the saved preview. Root also queried browser error logs after the old-page checks and received an empty array. This is an observed clean log for those checks, not a claim about every possible browser state. These local checks do not establish hosted publication.

## Ordered Plan and Verification
1. **Complete:** Solver reports the scoped UI correction and behavioral regressions implemented, including the initial review repair. Existing mining/backtest policy and the 70% default remain in scope for preservation; no data mutation by the solver was performed.
2. **Complete:** Independent targeted tests, archive preservation, and final separate review passed. All 11 templates were refreshed from their original embedded research data and the 1,060 non-HTML-file baseline remained unchanged, apart from the added UI default field in HTML.
3. **Complete:** Root browser-verified synchronized controls, changes/reset, visible Activity rejection reasons, legacy proxy labeling, and old/latest date navigation. Exact threshold boundaries are covered by behavioral tests; local browser observations are listed above.
4. **Pending:** Commit/push a PR, await required hosted CI and separate review, run the semantic audit, and merge through the protected workflow.
5. **Pending:** Observe Pages deployment and verify the published UI. Record actual outcomes; do not infer deployment from local tests or regenerated HTML.

Planned verification from repository root:

```powershell
python -m unittest discover -s python/tests -p 'test_beta*.py' -v
git diff --check
rust/target/debug/alpha-ovca.exe validate-brief workflows/runs/wf-beta-activity-ui-20261203/brief.json
rust/target/debug/alpha-ovca.exe verify-stream workflows/runs/wf-beta-activity-ui-20261203/events.json --brief workflows/runs/wf-beta-activity-ui-20261203/brief.json
```

Root test, preservation, browser, and final separate-review outcomes are recorded above. The approved local-preparation cycle contains seven events. Brief validation, all five closing event appends, and final stream validation exited 0; final phase is `completed`, with six evidence entries and bounded outcome `passed`. Required hosted CI, merge, deployment, and live verification remain pending. Local completion does not claim those outcomes.

## Negative Results

- The first brief used `domain=software`, which is not an allowed enum value. Validation rejected it; the domain was corrected to `infrastructure` before the accepted intake. No failed brief validation is represented as accepted.
- A proposed rebuild from current-store `latest_series` could pair archived summary metrics with newer curves for five archived models, according to the independent review. That approach was rejected; original per-page research payloads were preserved.
- Required hosted CI, merge, Pages deployment, and published UI verification remain pending for this change.

## Lessons Learned
A gate must expose its threshold, measurement and rejection reason consistently.
