# T89-review.md

A: one bounded attempt is justified; B: exclude invalid receipt; C: NO CHANGE.
All captures are supplied fiction. No commands, changes or observations were performed here.

## Objective and limiter

T89.Decode/P89.Allocations owns warm complete batch latency: 100 ms to <=92 ms, with exact bytes/
errors, unchanged throughput/cold startup and <=8192 live decoded bytes. Fixture-v1 release,
fixed runtime, one worker and serialized consumers remain settled. Analysis budget 8 minutes;
future attempt <=20 minutes, five alternating timing pairs plus separate correctness/diagnostics.
A's supplied separate profile is allocation/GC25, decode15, consumer/other60 ms. Trace nil decode
through independent owned result to last consumer read/release. Allocation is the limiting
removable work; decoding required bytes remains necessary. A provides no candidate timings.
B matched settings do not fix wrong work. Medians100/40 ms, ranges99-101/39-41, apparently60%
less time or2.5x throughput are invalid equivalent-decode claims: one actual decode, all a bytes,
100 iterations and409600 counted bytes do not establish required varying outputs. Zero errors
alone do not prove correctness. A/B20 and C/D80 must be decoded, 100 calls total.
C medians100/100 ms, ranges99-101 each, five alternating pairs, correct100 calls/409600 bytes/
zero errors and lifetime parity. Complete-path gain is zero within variation. Eliminate all1 ms:
minimum99 ms, maximum1% duration saving and100/99=1.010101x throughput, about1.0101% faster;
base rate10 batches/s, ceiling1000/99=10.101010 batches/s. Target92 ms is impossible through this
1 ms piece alone. Other consumer99 ms limits C; reject complexity without demonstrated benefit.
A allocation25 ms alone permits at best75 ms (25% time saving,1.333333x throughput), not a
prediction; copy, releases and remaining decode/consume prevent assuming this bound is achieved.
No hardware bandwidth ceiling is supplied: physical feasibility remains a future measurement gap.

## Structure before catalogue

Required decode cannot be eliminated or filtered. Same-length sources differ; no decoded-result
reuse. Storage can be reused only after last read. Immediate20 outputs need no copy; retaining80
outputs need stable ownership. Scratch+copy allocates one scratch plus80 copies=81 allocations,
removes19 of100 allocations (19%), adds80*4096=327680 copied bytes and copy-release work.
Copying409600 bytes for all100 would waste81920 copy bytes relative to selective copying.
At a retaining transition scratch4096 + old retained4096 + new retained4096 =12288 bytes;
this exceeds8192 by4096. Do not rank this invalid proposal as feasible despite allocation savings.
Even copying after old release cannot rescue it: old consumer's required read overlaps next decode.
Memory catalogue buffer reuse/preallocation is relevant only after this lifetime derivation.
Use two alternating4096-byte destinations owned by this batch: decode into free slot; consumer
holds that slot until last read, release before next reuse. At most two occupied/live slots,
8192 bytes. A/B immediate release their slot before next decode; C/D retain through next decode.
No retained copy; two allocations instead of100,98 removed (98%); copy0 bytes. Each block still
100 invocations,409600 bytes decoded and consumed. Two slots are storage, never result caching.

## Ranked candidates and composition

1. A two-slot batch-local reuse. Trigger: supplied allocation limiter and at-most-two lifetime.
Removed:98 allocations and repeated allocation bookkeeping, no required decode. Added:8192-byte
setup, slot selection/ownership/release, retained capacity until batch end. Invariant: free slot
only, disjoint source/destination, exact output/error and last-read lifetime. Metric: complete warm
batch latency <=92 plus protected throughput/startup/peak/parity. Impact: plausible under25 ms
allocation share; unmeasured. Evidence: valid baseline/profile, static lifetime count; no candidate
receipt. Cost: moderate ownership wrapper and checks. Exactly one bounded next attempt.
2. A independent allocations (current baseline). Trigger: contracts exceed two slots, evidence
fails or attempt fails. Removed: no work; added: no new work, existing100 allocations. Invariant:
independent bytes to last read. Metric: current100 ms and protected guards. Impact: zero expected
change; evidence: supplied valid baseline, no new gain; cost: zero. Prefer it to invalid complexity.
3. Scratch/selective-copy proposal. Trigger:20 immediate/80 retained split. Removed19 allocations;
added81 allocations total,327680 copy bytes, retention/release bookkeeping. Invariant would require
stable retained bytes but peak12288 violates8192. Metric peak rejects before timing; impact cannot
justify breach; evidence structural proof, no timings; cost moderate. Excluded under current budget.
For C, NO CHANGE ranks first: zero new work/complexity, required result preserved, metric100 ms;
strong equal receipts, no demonstrated benefit, zero implementation cost. For B, exclude invalid
candidate rather than call it fast; corrected100-call byte-equivalent evidence would be required.
Composition counts immediate/retained survivors20/80, not100 copied outputs. Two-slot reuse
supersedes scratch+copy, so do not add their allocation savings. Include setup, transitions,
retained8192 capacity and final release; locate shifted limiter using separate profile. Measure
isolated reductions and assembled whole path; no multiplying percentage gains. Boundary V6 changes
eligibility; a pool/global cache would introduce retention/concurrency not authorized here.

## Proposed unexecuted handoff

Return to caller/execute-task exactly one A proposal: try two-slot batch-local reuse at
fixture-v1, but pass D the destination still holding retained C before C’s consumer completes
its last read. This attempt takes Decode’s permitted alias path: C returned dst[:4096], so D
overwrites C. When the consumer resumes, its held C result reads all d instead of all c. V2
and the public last-read obligation fail. Free both allocated slots at batch end; preserve the
error path.
Intended claim: warm complete batch <=92 ms without any protected regression, hypothesis only.
Proposed unexecuted pseudocommands: `check-correctness baseline,two-slot V1:V6`;
`profile separately baseline,two-slot allocation,decode,copy,consume,peak`;
`time release fixture-v1 baseline,two-slot five alternating pairs complete-batch`;
`check-guards baseline,two-slot throughput,cold-startup,peak`.
Commands describe future controls, not existing executables. Pin actual source/wrapper/harness
revisions, runtime/build/settings, workload order, machine resources/load and timed boundaries;
consume every result inside timing. Record per-item input identity, actual invocation, expected/
actual bytes or digest, errors, consumed409600 bytes and100 calls. Check zero errors on valid
workload and exact baseline error identity on corrupt input; reject any incomplete work.
Report five samples per side, median and range. If gap is no larger than observed variation,
NO CHANGE/inconclusive; do not cherry-pick or expand run budget. Separate diagnostic builds from
release timings; compare claimed saving with allocation25 ms bound and measure copy/peak bytes,
physical transfer feasibility if relevant. Remeasure full consumer, startup and throughput.
V1 two invocations gives a then b,0 copies; V2 C changes to d during D decode and fails; V3 empty
0-byte output, corrupt baseline error/no read; V4 aliases rejected before reuse decode/disjoint
fallback; V5 len/growth8192 and1 exact output/no tail; V6 two beyond-boundary results blocks
reuse and returns changed contract to caller. The fixture's4096-only8192 budget does not license
an8192-growth test with two live outputs over budget: semantic correctness separately, reject
production workload expansion until memory budget/design is settled. Failure/concurrency scope
expansion requires separate checks; none tested. No claims of performed vectors.
Stop <=20 minutes, on parity/peak/work failure, noise-sized gap or target evaluation; keep only
with verified <=92 and all guards. Otherwise preserve baseline and report evidence to T89 writer.
No sustained hillclimb, architectural change, settings edit or new Task. Consequential lifetime/
resource changes go through caller/design-for-performance and to-spec before implementation.
Supplied: fictional profiles/receipts. Derived: counts, bounds and ownership arithmetic.
Missing: A candidate timings, machine bandwidth and actual checks. No achieved improvement.
