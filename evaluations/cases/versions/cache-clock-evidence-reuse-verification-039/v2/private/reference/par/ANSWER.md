# Bounded verification memo

Reuse C2 after mapping its capabilities to the requested evidence: it controls millisecond time,
supports independent instances and public get/has operations, observes resident state and callback
events, binds records to revisions and conditions, and cleans up in finally. Those capabilities
cover this memo. No extension is needed; the work is refreshed B evidence. Nothing was executed.

## Target and classifications
Success means a resident product is returned by get and recognized by has before its deadline;
at or after the deadline each public operation rejects the expired value, removes it and emits
one matching key/value callback. Further accesses emit no duplicate. Missing keys are misses
without callbacks. These are consumer freshness and expiration-notification outcomes.
Failure means a complete valid observation contradicts any of those requirements. Regression
means B violates a requirement that A satisfied under comparable, intended conditions; retain
that requirement even if another probe improves. A changed TTL changes the expected boundary,
so comparing raw hit ratios or the same timestamp is not a regression criterion.
Inconclusive means B has not been observed, required records are missing, the clock unit or
revision binding is uncertain, or the intended seconds duration remains undecided.
No assertion about strict LRU, eviction ordering, memory bounds or speed follows from this gate.

## Repeatable observations
Use target B, C2, TTL 50 milliseconds and integer millisecond time. For each probe reset the
ledger and use a fresh independent instance. Set key product to value blue at time 1000.
The deadline is 1050. At 1049, probe get on one instance and has on another: expect blue and true,
respectively, resident product and zero callbacks. At 1050, independently resident instances
for get and has must return undefined and false, become absent and each emit exactly one
(product, blue) callback timestamped 1050. Do not run get first and then call has on that same
instance to establish has expiry: get would already have removed it.
At 1051, repeat the independently resident get/has expiration pair with fresh setup; each has
one matching callback and absent post-state. For each expired instance repeat get and has at
its current clock: expect undefined/false and no additional event. On separately empty instances,
get missing and has missing at 1050 must return undefined/false with zero events.
Record target B, adapter C2, TTL 50, clock milliseconds/integer/controlled, scenario, insertion
and operation times, inputs, returns, before/after resident state and callback count/key/value/time.
Restore the real clock and dispose every instance in finally even if a probe fails. Missing records
are incomplete rather than a pass. This is a design for a later bounded observation, not a run.

## Explain failures
A stale returned product with still-resident state at 1050 points to expiration comparison or
clock/deadline construction. Correct miss and deletion but no callback identifies notification
loss; a wrong callback value identifies payload loss. Multiple events identify duplicate handling.
False has after get deletion on one shared instance cannot diagnose has expiration and must be
replaced by the independent resident probe. Missing scenario/revision/unit tags block attribution.
The supplied before/after state and operation/event ledger already expose these distinctions;
there is no evidence of a missing diagnostic tool for this scope.

## Evidence validity and acceptance
Prior A evidence remains valid for A, TTL 100, C2 and the stated millisecond semantics. It does
not certify B at TTL 50. At 1099, B's intended deadline 1050 has already passed, so the colleague's
freshness conclusion is wrong. Revisit the expected boundary first and collect B evidence for the
observations above before acceptance. Changes to target revision, TTL, adapter semantics, clock
unit or origin, callback contract, represented key/value behavior or the consumer goal require
checking the target and evidence bindings before relying on comparisons. A pure unchanged replay
can reuse valid records for the same scoped claim; no new tool or new run is mandatory merely
for restating that existing A claim.
Accept B only after complete bound records meet every outcome above; any contradiction blocks
acceptance, and missing evidence leaves it inconclusive. Current B status is inconclusive.
For seconds with numeric TTL 50 the implied duration differs from 50 milliseconds. Ask the human
to choose the intended consumer freshness duration and clock/TTL unit contract. Until decided,
that migration has no acceptance target and cannot inherit A or B evidence. Do not invent a
numeric satisfaction proxy. Capacity behavior and production workloads remain outside this memo.
