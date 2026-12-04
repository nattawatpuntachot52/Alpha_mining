# FIFO accounting and full history

## Independent Solution
Derived FIFO accounting pairs entry and exit evidence independently of operational TP lots. Owner specified 750 USDC initial capital. Persist baseline; retain raw history; sample presentation only. New order IDs retain ownership prefix and orphan TP suffix with model and entry/exit intended limit price.

## Evidence
Raw-fill table duplicated log presentation; prior CF counted only fully CLOSED execution lots. Snapshot writer pruned beyond 5000; analytics selected latest720 and used current cap times zone midpoint; ETH anchor reset at the selected window. Historical fills have incomplete legacy metadata; show provenance and do not manufacture missing observations.

## SCAMPER
Base: Z1 ledger/dashboard. Target: traceable FIFO cashflow and stable lifetime performance. Eliminate duplicate fill-log accounting and snapshot deletion. Reverse window-relative benchmark to persisted inception basis. Guardrail: separate accounting allocation from live order ownership; clearly label legacy coverage and funding exclusion. Smallest experiment: independent two-entry partial-exit FIFO fixture plus 5001-snapshot retention/restart fixture.

## Verification
Pending implementation. Use offline temporary SQLite fixtures and mock exchange. Commands: unittest discover test_live_z1*.py, git diff --check, alpha-ovca validate-brief/verify-stream, independent review, local isolated preview, required CI. Never run Z1Ledger against production DB during implementation; any inspection must be SQLite read-only and private evidence must stay out of the public packet.

## Negative Results
No funding data or actual cash-deposit ledger supplied; CF is trade-fee net before funding. Pre-snapshot market observations are unavailable and must not be invented.

## Lessons Learned
Capital allocation and benchmark origin must not be derived from mutable trading limits. Historical accounting and execution-lot ownership are separate views.
