# Publication authorization and verification

On 2026-12-03, after reviewing the bounded repair and the distinction between local verification and hosted recovery, the owner explicitly instructed: `push/merge ได้` (push/merge authorized).

This authorizes committing the existing bounded repair, pushing its feature branch, opening its pull request, and merging after the repository's required checks and review succeed. It satisfies the earlier publication hold; historical repair evidence and failed broad Windows diagnostics remain unchanged.

- Branch: `fix/alpha-factory-gate-pass-20261203`
- Base inspected: `830d9a35762fc75513865f48b4aaf4c6b8a3161a` (`origin/main`), whose changes since the previous local HEAD were confined to Beta result artifacts.
- Scope: `scripts/alpha_mining.py`, `scripts/alpha_daily_scheduler.py`, their two test modules, and this bounded repair packet.
- Current local verification: `python -m unittest discover -s python/tests -p 'test_alpha*.py' -v` passed 25 tests in 4.381 seconds, exit 0; `publication-tests.log`. The environment used the documented writable TEMP/TMP and UTF-8 settings.
- Independent pre-publication review: `/root/publication_review` found no blocking source defect or embedded secret in the intended files.
- Required hosted checks: `rust` and `python` on the final PR head, plus approval and resolved review threads as enforced by GitHub.
- Before merge: inspect all open PRs with the semantic audit and ensure the exact PR head has successful required checks.
- Hosted recovery remains unverified until an Alpha mining run on the repaired main succeeds. This file records authorization and preparation, not a claim that publication or recovery already succeeded.

The configured GitHub connector accounts have read-only access to this repository. The local Git credential was verified through the GitHub API as `nattawatpuntachot52`; credentials are not stored in this packet.
