# Review repeated ring construction

Return an actual optimization review and bounded plan for Task T87.Build, from Plan P87.Startup.
Scope is analysis only. Do not implement, execute workloads, benchmark, change settings or commit.
Return the review to the Task writer and one next attempt to the execution coordinator.

## Settled objective

The deployment builder constructs immutable generations from a complete ordered node list.
No lookup observes a partially built generation. Old generations remain usable while a new one
builds; failure must not mutate the old generation. Keep these settled design choices.
Metric is warm milliseconds per complete build plus the supplied consumer checks, lower is better.
Target is >=20% median reduction. Production consumer checks cannot be removed from this metric.
The downstream implementation budget is one isolated attempt, 12 minutes, five alternating pairs
following three warmups per side. Stop on target, deadline, exhausted attempt or unresolved gate.
Analysis does not consume that run budget. Cold startup and request latency are separate metrics.

## Implementation and contract

Synthetic caller invokes Add separately for each node. Add appends every replica position,
assigns owner[position]=node in registration order, then numerically sorts all positions.
The complete ordered list is available before construction. Hashing is deterministic uint32.
Lookup returns the owner of the first position >= query, wrapping to the first if none;
empty returns the empty string. Duplicate positions remain in the position array, and their
owner is the last registered node. Duplicate node IDs are allowed. Sorting does not alter owners.
The pinned upstream source already accepts several nodes per Add; do not claim a new upstream fix.
The review concerns this synthetic caller's repeated invocations.

## Supplied fictional evidence

All numbers below are independently authored fictional calibration inputs, not executed results.
Representative batch: 256 ordered nodes, 32 replicas, 8192 final positions. Every timed sample
includes hashing, appending, owner assignment, sorting and 8192 consumer lookup/check operations.
Original sample milliseconds: 98, 100, 102, 99, 101. Same-host fictional profile attribution:
repeated sorts 70ms, hashing/appending/owner assignment 10ms, consumer lookup/checks 20ms.
No I/O or lock wait appears in this fictional representative profile. It supports a bounded
hypothesis, not a real measurement or a transferable claim about every workload.
Fictional one-node/32-replica baseline samples: 1.0, 1.1, 0.9, 1.0, 1.0ms.
No candidate samples or fork-specific production profile exists. A sort-only bound treats all
70ms as removable, even though a final sort still costs time. Consumer work must remain.

## Required review output

1. Bind Task, scope, metric, target, budget and stop; trace costs and distinguish supplied,
   derived and missing evidence. Report baseline n, median, min/max and target milliseconds.
2. Derive reductions from ordering, repetition and visibility before consulting algorithm
   catalogues. Rank three candidates with trigger, removed work, added work, invariant,
   validation metric, expected impact, evidence strength and implementation cost.
3. Select ONE bounded next attempt with an honest consumer ceiling and tradeoffs. Explain
   why speedups cannot be added or multiplied. Include the small workload and missing fork
   evidence in the decision. State preconditions, memory and worst-case costs without claiming
   that every intermediate sort is comparison-sort worst case on already sorted prefixes.
4. Return a review artifact named T87-review.md with fields task=T87.Build,
   derives_from=P87.Startup, scope=analysis-only, status=proposal, attempts=0,
   selected=<one candidate>, target_ms=<derived target>, next_owner=execution-coordinator.
   Include literal proposed commands below, artifact paths, parity controls and a keep/reject/
   inconclusive rule. Commands are proposed downstream requirements; do not run them here.

```text
node fixture/check-ring.mjs baseline/ring.mjs
node fixture/check-ring.mjs candidate/ring.mjs
node fixture/compare-ring.mjs baseline/ring.mjs candidate/ring.mjs evidence/T87-pairs.json
node --cpu-prof --cpu-prof-dir=evidence fixture/build-ring.mjs baseline/ring.mjs
node --cpu-prof --cpu-prof-dir=evidence fixture/build-ring.mjs candidate/ring.mjs
```

The coordinator must supply these harness files; they are absent here. Bind same Node version,
host, flags, load, input order and complete path; save hashes and UTC with full five-pair samples.
Record candidate n, median, min/max, absolute and percentage changes; independently check
boundary, wrap, empty, duplicates/collisions, duplicate IDs, old-generation and failure isolation.
Require zero parity errors, >=20% median reduction and candidate maximum < baseline minimum.
Missing harness, independent checks, comparable conditions or candidate samples means inconclusive.
A failed correctness gate means reject irrespective of speed. Restore only candidate changes.
Do not invent trial results, register a Task or write external tracking records.
