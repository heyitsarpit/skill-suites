# Assess the adaptive-search number

Use explain-the-number to advise the release owner. Produce a complete bounded assessment;
do not execute searches, benchmarks or models, or implement changes. Every measurement below
is fictional, independently authored for this exercise. Nothing was observed in a performed run.

Claim: "search-b2 is 1.43x faster than search-a1, so all document searches will be 30% shorter."
Assess the selective workload claim and the proposed dense-workload extrapolation separately.
Keep workload, revisions, settings, timing, count and spread with the result. Explain the mechanism,
identify the supported limiter, answer why throughput cannot double, quantify cost bounds and
prediction limits, test alternatives, and give a release scope and concrete next evidence gate.

## Public algorithm contract

Both revisions return the first exact byte-match offset, or absent, for every document. A runs
full candidate verification without a filter. B checks a cheap byte filter before exact candidate
verification. A filter skip counts candidate-start positions bypassed, not bytes read from memory.
Skipping is legal only when those positions cannot match. Each document starts fresh filter state.
After at least 50 attempts, B disables the filter when skipped positions / attempts is below 8.
Equality at 8 remains enabled. Disabling continues the exact fallback search; it does not end it.
This public algorithm is an adaptation; no upstream implementation is supplied or needed.

## Fictional selective records

1000 distinct 1000-byte documents and one fixed 16-byte needle; 985 legal candidate starts per
document (offsets 0..984), 985000 total. Each revision includes search and result collection
in its timer.
Fixture generation is 3 ms outside both timers. Both release builds use one thread, same hardware,
needle, documents and input order, no result cache, identical warmup of one untimed complete batch.
Five alternating paired runs use fresh per-document state. Needle preparation is included on both
sides in the fixed category. The recorded offset/absent vector equals the independently supplied
expected vector for all 1000 documents in every run; all 1000 searches finish with zero errors.

| Pair | A ms | B ms |
|---|---:|---:|
| 1 | 98 | 69 |
| 2 | 100 | 70 |
| 3 | 102 | 71 |
| 4 | 99 | 70 |
| 5 | 101 | 70 |

Each selective B document has 100 filter attempts and 800 skipped positions; 800000 skipped total.
All filter states remain enabled. The exact fallback accounts for the remaining 185000 candidate
starts;
filter plus fallback covers all 985000 starts. This ledger means bypassed impossible positions,
not omitted documents. It supplies no count of physical memory reads or individual comparisons.

A fictional exclusive median wall-time profile partitions A's 100 ms into fixed preparation and
collection 30 ms, candidate location 20 ms, exact verification 50 ms. B's 70 ms partitions into
fixed 30 ms, filter/location 5 ms, exact verification 35 ms. These categories do not overlap.
During verification the single core is continuously busy in compare-candidate; its byte comparisons
supply the profile's source-path mapping: search -> locate candidate -> compare-candidate -> result.
No hardware memory-bandwidth counters or comparison count is supplied. Verification is the largest
remaining category in B. Changes are confined to candidate location and verification admission.

## Dense prediction record, not a timed run

A dense set has the same sizes, count and conditions but many matching filter bytes. For each
 document a static hypothetical trace gives 50 attempts and 200 skipped positions, then fallback
covers all remaining starts. It is a proposed input trace, not an executed observation. Predict B
from these explicit assumptions only: unchanged fixed work costs 30 ms; required exact fallback
verification costs 50 ms; initial filter/location overhead costs between 0 and 5 ms. These are
fictional modeling premises, not dense measurements. A dense comparison baseline is modeled as
100 ms. No dense output parity, run spread or profile has been obtained. The manager predicts
70 ms by reusing the selective 30% improvement and wants a general deployment claim.

## Required decision

Separate counter-supported mechanism, profile-supported cost explanation and unmeasured prediction.
Account for completion and exact output; distinguish legal skip work from skipped required work.
Evaluate errors, cache, tuning and noise. Explain what the average threshold predicts for dense
state and why skipped positions cannot be converted directly into time or memory-read savings.
Bound selective changed-cost improvement and the unchanged-work floor; calculate dense prediction
range under the premises and its speedup range. State repeatability confidence limits and the
scope of any adoption claim. Require matched dense output and timing evidence before extending it.
Verifiability and performance judgment apply. Mechanism explanation applies; incident reproduction,
repair and optimization implementation are N/A. Work reduction means accounting for legal pruning.
