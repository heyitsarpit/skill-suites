# T87-review.md

## Objective and evidence

task=T87.Build; derives_from=P87.Startup; scope=analysis-only; status=proposal; attempts=0.
selected=batch-all-nodes; target_ms=80; next_owner=execution-coordinator.
Metric: warm complete build plus 8192 consumer checks in milliseconds. Target >=20% reduction.
One downstream isolated attempt, 12 minutes, three warmups per side and five alternating pairs;
stop at target, deadline, attempt exhaustion or unresolved gate. Return this review to Task writer.
No implementation, workload execution, benchmark, settings change or Task registration occurred.

Supplied fictional baseline has n=5, median=100ms, min=98ms, max=102ms. Target=100*0.8=80ms.
The fictional profile attributes 70/100ms to repeated sorts, 10ms to population, 20ms to consumer.
Data flow: ordered nodes -> replica hashes -> append/overwrite owners -> repeated sort -> publish
complete immutable generation -> consumer checks. Repetition, not lookup traversal, is the
supplied limiter. Attribution is fictional evidence, not an independently executed diagnosis.
Missing: candidate timings, final-sort cost, allocation peaks, small-workload candidate and the
production fork profile. The selected attempt remains a hypothesis pending those observations.

## Structural reductions before catalogue

Intermediate order is unobservable: defer ordering until all nodes are appended, retaining input
registration order for owner writes. Do not deduplicate positions or sort nodes. Equivalent work
is repeated on expanding prefixes; remove those intermediate sorts while keeping the final sort.
The query sees all positions; pruning cannot safely remove arbitrary positions. Consumers need
first >= and wrap, so removing their checks changes the settled metric. Only after deriving this
reduction, formulation's offline processing and algorithms' sorting/binary-search apply.

## Ranked candidates

1. batch-all-nodes. Trigger: full list known and no intermediate visibility. Removed: 255 sort
   invocations. Added: batch argument assembly/call overhead; one final sort remains. Invariant:
   same replica append sequence, owner overwrite order, positions and final numeric ordering.
   Metric: complete build/check ms. Highest expected impact under fictional 70% sort profile;
   evidence strong structurally but numerical benefit unmeasured. Low implementation cost:
   call existing batch Add once. No contract change needed; preserve independent generation.
2. append-then-finalize. Same trigger and removed sorts; added builder API, finalization state,
   publication guard and maintenance. Same order/collision invariant plus never publish unfinished
   state. Same complete-path metric. Similar potential savings, weaker necessity evidence and
   higher implementation cost than rank 1; do not stack it with batch-all-nodes.
3. reserve-position-capacity. Trigger: allocation growth confirmed in the target fork. Removed:
   some reallocations/copies; added sizing/overflow checks and earlier retained capacity. Invariant:
   unchanged positions, owners and publication. Same metric plus peak memory. Lower expected
   impact: profile does not isolate allocation from its 10ms population bucket. Evidence weak;
   medium implementation cost and memory tradeoff. Defer until post-attempt profile justifies it.

## Selected proposal and limits

Choose batch-all-nodes only. Let final-sort-plus-added-overhead cost be s ms: hypothetical complete
cost=30+s, reduction=(70-s)%, so target requires s<=50ms. This is a conditional cost model, not a
candidate measurement. Sort-only impossible ideal s=0 gives 30ms, at most 70% reduction and
100/30=3.333x speedup. Consumer alone imposes >=20ms and <=5x even if all builder work vanished.
The tighter sort-only bound retains the 10ms population cost. Neither ceiling establishes a gain.
For one node there is already one final sort: no sort invocation is removed. Its supplied n=5,
median=1.0ms and range 0.9-1.1ms establish no candidate improvement; batching overhead can regress.
Check that workload separately; do not transfer the 256-node hypothesis or production claim.

With N nodes, R replicas and M=N*R, append/hash/map work remains M operations with hashing cost
priced separately; final comparison sort has O(M log M) worst case, lookup O(log M) per query.
For separate calls, comparison-sort upper bound is sum O(kR log(kR)), k=1..N, not a measured
lower bound: existing sorted prefixes and implementation adaptivity matter. Both retain O(M)
positions and up to O(M) owners; assembly may add O(N) node references. Old/new generations can
coexist; price combined peak memory. No extra copy of all positions is required by batch calling.
Candidates 1 and 2 remove the same sorts; count that saving once. Candidate 3 acts on remaining
population, not original full cost. Do not add percentages or multiply independently guessed
speedups; remeasure complete path and its new limiter after the single attempt.

## Coordinator handoff and validation

Execution coordinator supplies absent harness, isolated baseline and candidate paths; keep
settled immutable-generation design and original input order. No dependent contract proposal.
Proposed commands (none run):

```text
node fixture/check-ring.mjs baseline/ring.mjs
node fixture/check-ring.mjs candidate/ring.mjs
node fixture/compare-ring.mjs baseline/ring.mjs candidate/ring.mjs evidence/T87-pairs.json
node --cpu-prof --cpu-prof-dir=evidence fixture/build-ring.mjs baseline/ring.mjs
node --cpu-prof --cpu-prof-dir=evidence fixture/build-ring.mjs candidate/ring.mjs
```

evidence/T87-pairs.json must retain full five alternating pairs, three warmups per side, n,
median/min/max, candidate-minus-baseline absolute ms and (baseline-candidate)/baseline*100 gain,
Node version, host, flags, load, same ordered inputs, complete-path work counts, hashes and UTC.
Collect profiles separately from timing; inspect removed sorts AND added assembly/final sort.
Independent parity controls: empty -> ''; positions [10,20], query10 -> owner10, query11 -> owner20,
query21 -> owner10; collision A then B at10 retains [10,10] with owner B. Duplicate IDs retain
replicas. Rebuild leaves old generation's lookup unchanged; failed build leaves old usable.
Check representative and one-node workloads; compare peak simultaneous old/new memory.
Keep only zero errors, independent controls PASS, >=20% median gain AND candidate max < baseline
min under equivalent conditions. Reject any parity failure regardless of gain; reject comparable
valid samples failing a performance gate. Missing harness, samples, checks or conditions means
inconclusive, never keep. Restore only candidate changes on reject/inconclusive and preserve
baseline/evidence. Return evidence to Task writer; the coordinator owns implementation.
Current disposition: bounded proposal, no executed improvement. Next owner supplies the harness
and verifies the production fork has the same repetition and visibility preconditions first.
