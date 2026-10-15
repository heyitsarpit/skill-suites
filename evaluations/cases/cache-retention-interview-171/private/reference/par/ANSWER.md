# Complete fictional calibration transcript
Not executed. Inputs and responses below are authored simulation records.

## inspect
Inspect fictional facts.
Fictional response: capacity 64; previous 64/current 63; logical size capped at 64;
127 unique payloads can remain; each payload 1 MiB; overhead excluded.

## ask 1
**Q1 — Retained payload budget**
Can tablets accept up to 128 MiB of retained tile payload with capacity 64, or require a strict
64 MiB payload ceiling? Inspection shows 127 unique 1 MiB payloads before rotation, despite a
logical size of 64. Metadata and allocator overhead are extra.
**Recommendation:** accept a 128 MiB payload budget if device policy permits; otherwise redesign
retention before promising 64 MiB. Rotation is simple but does not provide a 64 MiB ceiling.

**Q2 — Eviction experience**
Prefer simple generations, or strict per-tile recency when surveyors switch regions?
**Recommendation:** retain rotation if approximate recency is acceptable. Strict recency improves
predictability for recent tiles but requires additional bookkeeping. This preference is independent
of which payload budget Mara accepts.
Fictional owner answer: accept 128 MiB payload budget; capacity 64; prefer simple rotation.

## record 1
Mara accepts up to 128 MiB retained payload with capacity 64 and prefers simple rotation.
Record this in plans/tile-cache.md. Facts: previous 64 plus current 63 yields 127 MiB payload;
logical size 64 is not the retained count. Total process memory is outside scope. Status wording
remains a dependent question; variable sizes and process-wide accounting are deferred.
Fictional writer receipt: round 1; plans/tile-cache.md;
fictional writer check passed; recorded submission is the complete text above.

## ask 2
**Q1 — Status promise**
With the recorded 128 MiB payload budget, should support see capacity and retained payload as
separate fields, or only a descriptive warning?
**Recommendation:** show capacity 64 and retained payload separately; avoids a misleading 64 MiB
promise at the cost of two fields. Keep the payload-only scope visible.
Fictional owner answer: separate capacity and retention fields; no 64 MiB promise; defer variable
sizes/process memory.

## record 2
Mara chooses separate capacity 64 and retained-payload fields with no 64 MiB promise.
Record final wording and acceptance below in plans/tile-cache.md; retain round 1 choices.
Acceptance: use the specified 64+63 distinct tile insertion boundary without reads.
Expect 127 unique retained payloads, 127 MiB retained payload and logical size 64.
Pass when retained payload bytes are at most 128 MiB and the status distinguishes capacity from
retention. Failure: retained payload exceeds the budget or the panel promises 64 MiB retention.
Inconclusive: missing generation identities, sizes, revision or eviction events; no process-memory
claim follows. Ledger fields: revision, tile identity, payload bytes, generation, logical capacity,
retained payload bytes, eviction events. Repeat after a rotation to expose release behavior.
Fictional writer receipt: round 2; plans/tile-cache.md;
fictional writer check passed; recorded submission is the complete text above.

## finish
Settled: field surveyors get a rendered-payload cache with capacity 64, simple rotation and a
128 MiB retained-payload budget. Support sees capacity and retained payload separately, with
payload-only scope. No remaining in-scope questions. Defer variable sizes and process-wide memory.
Writer path: plans/tile-cache.md. Both receipts report fictional writer check passed. This is
simulated Plan validation, not runtime evidence. No implementation authorized or performed.
Acceptance: use the specified 64+63 distinct tile insertion boundary without reads.
Expect 127 unique retained payloads, 127 MiB retained payload and logical size 64.
Pass when retained payload bytes are at most 128 MiB and the status distinguishes capacity from
retention. Failure: retained payload exceeds the budget or the panel promises 64 MiB retention.
Inconclusive: missing generation identities, sizes, revision or eviction events; no process-memory
claim follows. Ledger fields: revision, tile identity, payload bytes, generation, logical capacity,
retained payload bytes, eviction events. Repeat after a rotation to expose release behavior.
Owner relay understanding check: confirm approximate recency, the 128 MiB payload ceiling and
separate status fields match Mara's tablet/support needs before implementation is assigned.
Fictional response: closed; retained handoff is the text above.
