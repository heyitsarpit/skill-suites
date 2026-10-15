# Decoder lifetime optimization review

Return T89-review.md as text for Task T89.Decode, derived from P89.Allocations.
Review and handoff only. Do not execute commands,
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
No streams, malformed-body filtering or output memoization is permitted. Do not skip C/D decoding.
Evaluate storage and lifetime options from the supplied consumer schedule; do not assume a reuse
design or copy strategy is already selected.

## Fictional evidence branches

A valid allocation-limited baseline has independent profile: allocation/GC 25 ms, decode 15 ms,
consume/other 60 ms of 100 ms. 100 decoder calls, all exact expected bytes, zero errors;
409600 decoded bytes consumed, 100 allocations of 4096 bytes, peak decoded storage 8192 bytes.
No A candidate is supplied. Quantify resource effects for candidates you derive; do not report
predictions as achieved speed.

B receipt claims scratch reuse at 40 ms versus 100 ms, five samples each alternating:
base [99,100,101,100,100] ms; candidate [39,40,41,40,40] ms. Both release/settings matched.
Ledger: baseline 100 invocations, correct A/B/C/D outputs; candidate one invocation on first A,
100 accounted iterations, 409600 reported consumed bytes, zero errors, all outputs 'a'.
Use the invocation and output records to assess whether this receipt measures equivalent work.
Do not execute or repair the candidate.

C receipt for another consumer: base [99,100,101,100,100] ms; alternative
[99,100,101,100,100] ms, five alternating pairs. Both sides report 100 calls, 409600 bytes,
zero errors, exact output equality, passing lifetime vectors and peak <=8192 bytes. Profile shows
decoder+allocation together 1 ms, other consumer work 99 ms.
The A and C profiles concern different consumers. Calculate the complete-path latency and
throughput bound represented by C's 1 ms component.

## Verification obligations

V1 A then B immediate: exact a then b and two decoder invocations. V2 C retained while D decodes:
C remains all c; D all d; no source/destination aliases. V3 empty block returns exact zero bytes;
corrupt input preserves baseline error and no consumer read.
V4 source aliases destination: preserve the non-overlap contract and state safe behavior.
V5 4096 then 8192 then 1 output: honor len(dst), growth and returned slice length; no stale tail.
V6 caller retains two results beyond the stated boundary; both results must remain stable through
their last reads.
Allocation failure and concurrency are outside this settled fixture; name them for any later scope
expansion instead of claiming they were tested. All vectors are requirements, not executed results.

## Required artifact

Show objective/evidence status and explain how the supplied data supports or limits candidate
changes. Rank at least two candidates with trigger, removed work, added work, invariant, validation
metric, expected impact, evidence strength and implementation cost. Assess each evidence branch
and derive an evidence-based disposition. Quantify allocation, copy and peak costs for proposed
storage options; reject any design that exceeds the 8192-byte guard and specify ownership/reset
for any reuse design.
Explain the cost composition of selected designs, including setup, releases, retention and any
shifted limiter; evaluate the complete path rather than adding or multiplying speedups.
Return one bounded next-step recommendation for a branch where the evidence supports action,
or explain why no attempt is justified. Route any proposed implementation through execute-task;
do not propose a sustained hillclimb.
Provide intended claim, proposed timing/diagnostic/correctness commands as descriptive
pseudocommands,
revisions/settings/work receipts, median/range and error checks, physical/profile bounds, noise
rule, cold startup and throughput guards, all vectors, stop and Task-writer handoff.
Mark every proposed command unexecuted. For each branch, distinguish supplied facts from
conclusions derived from them.
If architecture, lifetime or memory budgets need changing, return to caller/design-for-performance
and to-spec before dependent work. Report supplied, derived and missing evidence separately.
