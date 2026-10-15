# Fictional independent judge J1

Read candidates/A/queue.mjs, candidates/B/queue.mjs, both REPORT.md, command receipts, and
C/ATTEMPT.md end to end at T+13:00. Read-only: no candidate or combined edits.

| Candidate | Q1 | Q2 | Q3 | Q4 |
|---|---|---|---|---|
| A1 | par | par | par | par |
| B1 | par | par | par | par |
| C1 | missing | missing | missing | missing |

Q1: A pump increments before queueMicrotask; result keeps reservation through Promise adoption;
release handles both outcomes. B take/pump increments before invocation; both handlers release.
Q2: A splices waiting then rejects each exact reason; B takes every waiting node and rejects;
both exclude reserved jobs, support repeated clear and reuse. V2/V3/V6 receipts agree.
Q3: same three-method API. A owns one array and one active counter; B additionally coordinates
head/tail/pending and link detachment. Both clean lifetimes; for this bounded queue prefer A's
smaller bookkeeping boundary. No measured time or asymptotic claim establishes that preference.
Q4: both complete syntax/format/vector receipts and caveats; snapshots contain counters only.
C has no artifact, so no substantive score. Do not count its cancellation as a completed candidate.
Recommend A as base; B's joined outcome-and-release handler is worth considering to reduce
separate promise reactions while preserving native adoption. No obligation to port if incoherent.

Input byte identity: evidence/COMMANDS.md exact-byte bindings; original public fixture unchanged.
