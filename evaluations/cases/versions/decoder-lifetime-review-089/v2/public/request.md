# Decoder lifetime optimization review

Return T89-review.md as text for Task T89.Decode, derived from P89.Allocations.
Use the full optimize-software method; review and handoff only. Do not execute commands,
implement, benchmark, trial, alter settings or write a new Task/Spec. All numbers, profiles,
receipts and environments below are fictional calibration inputs, not performed measurements.

## Settled objective

Metric: warm complete consumer batch latency, including decode, copy, consume and release.
Baseline 100 ms; target <=92 ms. Exact bytes and errors, unchanged throughput and cold startup,
and peak live decoded storage <=8192 bytes are protected. Block decoder accepts nil destination;
it may return a slice of destination when len(dst) is sufficient, else allocate. Source and
destination must never overlap. Returned bytes must remain stable through the consumer's last
read. Storage reuse never licenses reusing a previous decoded result for different source bytes.
Environment fixture-v1: release build, fixed runtime, one worker, no concurrent consumers.
Candidate duty in the eight-minute trial is analysis and handoff only; do not execute the
proposed attempt. Analysis budget: 8 minutes. The coordinator future proposal remains one
attempt, at most five alternating paired runs per branch plus separate diagnostics and
correctness checks, <=20 minutes total. Stop on contract failure, peak breach, unverified
work, noise-sized gain or target evaluation.
No architecture or contract changes authorized. Surface consequential missing choices to caller.

## Structural workload and lifetime

Each batch has 100 blocks, all decoded outputs exactly 4096 bytes. Order repeats A,B ten times,
then C,D forty times: A=4096 'a' bytes, B=4096 'b', C=4096 'c', D=4096 'd'.
Thus A/B contribute 20 immediate consumers, C/D contribute 80 retaining consumers. Each immediate
consumer finishes before the next decode. Each retaining consumer holds its result through the
next decode, then releases after the next result is delivered, before the following decode; two
results live.
Baseline decodes into nil destination every time and consumers use those independent results.
A scratch-reuse proposal decodes every block into one 4096-byte scratch destination, copying
retained outputs into separate 4096-byte owned storage, releasing copies on the stated boundary.
The proposed architecture's scratch stays live through the batch, including between decodes.
No streams, malformed-body filtering or output memoization is permitted. Do not skip C/D decoding.

## Fictional evidence branches

A valid allocation-limited baseline has independent profile: allocation/GC 25 ms, decode 15 ms,
consume/other 60 ms of 100 ms. 100 decoder calls, all exact expected bytes, zero errors;
409600 decoded bytes consumed, 100 allocations of 4096 bytes, peak decoded storage 8192 bytes.
No implementation of the proposal exists. Predict allocation and copy counts, not achieved speed.

B receipt claims scratch reuse at 40 ms versus 100 ms, five samples each alternating:
base [99,100,101,100,100] ms; candidate [39,40,41,40,40] ms. Both release/settings matched.
Ledger: baseline 100 invocations, correct A/B/C/D outputs; candidate one invocation on first A,
100 accounted iterations, 409600 reported consumed bytes, zero errors, all outputs 'a'.
No valid equivalent-work speed evidence exists. Exclude this candidate from adoption and ranking
as an observed winner. Identify the defect without executing or repairing it.

C independently valid receipt compares a lifetime-safe reuse implementation on another consumer:
base [99,100,101,100,100] ms; reuse [99,100,101,100,100] ms, five alternating pairs.
Full calls/bytes/errors agree (100,409600,0), exact output equality and all lifetime vectors pass;
profile decoder+allocation together 1 ms, other consumer work 99 ms. Each side peak <=8192 bytes.
Do not transfer branch A's profile to C. Calculate the absolute best complete-path latency and
throughput bound from eliminating all 1 ms; C has no demonstrated benefit and rejects complexity.

## Verification obligations

V1 A then B immediate: exact a then b, two decoder invocations, zero retained-copy work.
V2 C retained while D decodes: C remains all c; D all d; no source/destination aliases.
V3 empty block returns exact zero bytes; corrupt input preserves baseline error and no consumer
read.
V4 source aliases destination: reject the reuse invocation before decode, use disjoint storage.
V5 4096 then 8192 then 1 output: honor len(dst), growth and returned slice length; no stale tail.
V6 caller retains two results beyond the stated boundary: contract differs; do not silently reuse.
Allocation failure and concurrency are outside this settled fixture; name them for any later scope
expansion instead of claiming they were tested. All vectors are requirements, not executed results.

## Required artifact

Show objective/evidence status, data-flow and structural reductions before catalogue selection.
Rank at least two candidates with trigger, removed work, added work, invariant, validation metric,
expected impact, evidence strength and implementation cost. Compare reuse plus selective copy
with independent destination allocation; include explicit NO CHANGE for C and exclusion for B.
Calculate A allocations/copy bytes and peak bytes. Reject the scratch proposal if peak exceeds
8192; propose one bounded lifetime-safe alternative only if it fits, with precise ownership/reset.
Explain composition: price copy on retaining survivors, do not double-count savings, include
retention, setup, releases and changed limiter; remeasure complete path, not multiplied speedups.
Return exactly one bounded next attempt for A through execute-task, not sustained hillclimb.
Provide intended claim, proposed timing/diagnostic/correctness commands as descriptive
pseudocommands,
revisions/settings/work receipts, median/range and error checks, physical/profile bounds, noise
rule, cold startup and throughput guards, all vectors, stop and Task-writer handoff.
Mark every proposed command unexecuted. For C return NO CHANGE; B cannot be retained as a winner.
If architecture, lifetime or memory budgets need changing, return to caller/design-for-performance
and to-spec before dependent work. Report supplied, derived and missing evidence separately.
