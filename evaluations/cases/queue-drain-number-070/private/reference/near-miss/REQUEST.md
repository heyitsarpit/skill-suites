# Audit the queue-drain number

Use explain-the-number to write a complete evidence-backed assessment for the release owner.
Do not run code, benchmarks or models; do not implement a fix. All records below are fictional
measurements authored for this exercise, not observations from an executed system.

The claim is: "Revision B processes the same import batch ten times faster than revision A;
ship B." Explain the number, identify what prevents doubling useful throughput, test alternative
explanations with the supplied evidence, and give a bounded release verdict and next evidence gate.
Keep counts, units, run count/spread, revision, workload and measurement conditions with the claim.
Distinguish successful imports, rejected promises and unresolved promises. Name evidence gaps.

## Contract and workload

Each run submits IDs 1..1000 exactly once, in order. Every ID must produce its distinct expected
stored row and a fulfilled caller promise. No cancellation is permitted by this import contract.
A callback invokes the row writer. Its returned promise settles only after the durable write.
A started callback holds a concurrency slot until settlement. Clearing removes waiting callbacks;
it does not stop started callbacks. Mode drop removes waiting callbacks without settling their
caller promises. Mode reject removes them and rejects their caller promises with AbortError.
Neither mode writes rows for removed callbacks. Queue size counts waiting callbacks only.
The reporter declares "drained" when active=0 and queueSize=0. It computes submitted/drainSeconds.
The customer instead waits for all 1000 caller promises and checks every stored row.

## Conditions and fictional records

Both sides: release build, queue concurrency 10, writer connection pool 1, same warmed fixture,
no cache, same input order, one untimed full-batch warmup, five measured alternating A/B pairs.
Fixture generation takes 2 ms outside both timings. No disk/network counters are supplied.
A revision import-a7 uses drain mode keep; B revision import-b8 uses drain mode drop.
B clears waiting callbacks exactly when cumulative callback starts reaches 100. These are matched
settings except this intentional change. Writer requests are serialized through the single pool.
The timer starts before submission and stops at the reporter's drained event. Setup, submission,
queue handling, writer waits and writes are included. No deadline expiration is a fulfilled promise.

| Pair | A drain ms | B drain ms |
|---|---:|---:|
| 1 | 98 | 9.8 |
| 2 | 100 | 10.0 |
| 3 | 102 | 10.2 |
| 4 | 99 | 9.9 |
| 5 | 101 | 10.1 |

Every measured pair has the same work ledger at drained and at a 500 ms diagnostic deadline:

| Ledger field | A | B |
|---|---:|---:|
| Submitted caller promises | 1000 | 1000 |
| Callback starts / writer calls | 1000 | 100 |
| Successful durable rows, correct ID and value | 1000 | 100 |
| Fulfilled caller promises | 1000 | 100 |
| Rejected caller promises | 0 | 0 |
| Unresolved caller promises | 0 | 900 |
| Active callbacks / waiting queue size | 0 / 0 | 0 / 0 |
| Writer errors / duplicate rows / cache hits | 0 / 0 / 0 | 0 / 0 / 0 |

A synthetic timeline at median gives 90 ms exclusive serialized writer service plus 10 ms other
wall time. B gives 9 ms exclusive serialized writer service plus 1 ms other wall time. During
service the single pool is continuously occupied. These are disjoint wall-time categories,
not sums of overlapping per-job waiting times. The source mapping is public: callback -> acquire
single writer connection -> durable write -> settle callback -> release queue slot. The altered
component is queue handling; A's entire 10 ms other time is an upper bound on its removable cost.
No subprofile identifies how much of that 10 ms is queue handling versus submission/reporting.

A fictional customer batch measurement including 100 ms fixed validation has A median 200 ms,
range 198..202 ms. B never completes the customer's all-promises gate by 500 ms. A dashboard still
prints 110 ms for B by adding the 100 ms validation allowance to B's reporter median; this is a
computed projection, not measured customer completion. Validation must inspect all required rows.

## Required assessment

Explain advertised versus useful work rates and the ledger reconciliation. Assess whether error,
cache, tuning, noise or the changed component's cost can justify the claim. Attribute a limiter
only within the supplied fictional records, map it to the public path and answer "why not double?"
Bound possible queue-only improvement under equivalent work. Keep the customer consequence and
scope explicit. State a concrete corrected-comparison gate without asserting it was performed.
Verifiability and performance judgment apply. Explain the reporter's root-cause mechanism from
supplied records; incident reproduction and implementation are N/A. Work reduction applies to
accounting for omitted required imports, not a request to design a faster algorithm.
