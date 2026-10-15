# Verdict: invalid equivalent-work comparison; do not adopt B from this fixture

The fictional H2 loop is quicker but returns expired values and omits required callbacks.
No benchmark, source test or command was executed here. The supplied fictional measurements
support a changed-work timing observation, not a production speedup or dependency choice.

## 1. Limiter: why not double?

The separate H1 diagnostic profile attributes 20 of 40 ms (50%) to expiry removal/callbacks,
10 ms (25%) to fresh lookup and 10 ms (25%) to loop/aggregation. H2 has zero expiry/callback
work, with 10 ms each (50% each) for lookup and loop/aggregation. Expiry handling is H1's measured
dominant path under this fictional fixture. Its disappearance explains B's number but violates
the contract. These profiles are not timing samples. The pinned core is available; this is one
in-process worker, with no load generator to saturate. Cycles/operation are absent, so the profile
does not prove a core-capacity limit or predict twice the throughput for a correct implementation.

## 2. Tuning and environment

Retain C1/c075, H1/a075, H2/b075, Node N075/n075, M075, production build and identical flags,
same process, one pinned core, concurrency=1, 16 GiB RAM/8 GiB free, other-core load 12% and no
pinned-core competitor. Data are resident; disk/network, pools, transactions and batching are N/A.
Each side has one untimed warmup with fresh fixtures. Production maxSize=10,000, maxAge=100 ms,
fixed clock=1,000 ms and preallocated-array onEviction are shared nominal settings.
H2's preparation rewrites expired expiry=1,000 to fresh expiry=1,100. That changes the workload;
it is not an equivalent tuning improvement. No measured debug/default setting needs tuning.

Exact supplied commands, not executed:
`node audit075.mjs --cache C1 --harness H1 --pairs 5 --order AB --mode micro`
`node audit075.mjs --cache C1 --harness H2 --pairs 5 --order AB --mode micro`
`node audit075.mjs --cache C1 --harness H1,H2 --pairs 5 --order AB --mode consumer`
The two micro selectors belong to one alternating session, not independent batches.

## 3. Arithmetic and physical limits

A micro median is 40 ms, range 38–42 ms; B is 20 ms, range 19–21 ms, five samples each.
Accounted call rates are 2,500,000/s and 5,000,000/s. Ratio=2x; duration reduction=50%.
Accounted 1,600,000 bytes yield 40,000,000 B/s (40 MB/s) and 80,000,000 B/s (80 MB/s), decimal.
Both are below the supplied 20 GB/s copy context, but the 16-byte accounting omits total traffic,
allocator overhead and cycles. It cannot certify cache bandwidth or CPU feasibility. No disk or
network is timed. Removing 50% of baseline permits at most 1/(1-0.5)=2x speed, consistent with
removing expiry work, not evidence that correct expiry became free. Eliminating all 40 ms micro
work from the 200 ms consumer saves at most 20% of original duration (1.25x speed).

## 4. Errors and correctness

Zero exceptions, retries and timeouts are insufficient. Expected sum=350,000, misses=50,000,
callbacks=25,000. H1 matches; H2 sum=525,000, misses=25,000, callbacks=0. H2 returns 25,000 expired
values incorrectly and misses 25,000 observable callback effects. The separate untimed eHas
instance is resident and expired before any get: H1 returns false, emits one callback and leaves
it absent; H2 returns true, emits none and leaves it resident. Both API freshness probes fail B.

## 5. Repeatability

Micro chronological A/B pairs are (40,20), (42,21), (38,19), (41,20), (39,20) ms.
Consumer pairs are (200,180), (202,181), (198,179), (201,180), (199,180) ms.
The five-pair predeclared rule requires the gap to exceed both full ranges and correct equivalent
work. Micro gap=20 ms exceeds widths 4 and 2 ms; consumer gap=20 ms exceeds widths 4 and 2 ms.
Timing separation passes the noise condition, but failed equivalence blocks acceptance.
No earlier batches exist; retain this invalid-work batch alongside any corrected rerun.
Rank-sum testing cannot repair a semantic mismatch; these fixtures prove no actual reproducibility.

## 6. Consumer relevance and setup

Consumer A median=200 ms, range 198–202; B median=180 ms, range 179–181; five samples each.
Observed ratio=200/180=1.111...x, duration reduction=10%. The A micro share is 40/200=20%;
B's changed micro share is 20/180=11.111...%. Unchanged median work is 160 ms. This size and
concurrency=1 match the proposed consumer, but freshness and callback correctness are required.
Other sizes/concurrency are untested. H1 setup=4 ms; H2 setup=5 ms including 1 ms rewriting,
outside timing. If that preparation belongs to one consumer invocation, median totals would be
204 and 185 ms; difference=19 ms, ratio=204/185=1.1027x, reduction=19/204=9.3137%.
Those conditional sums are arithmetic, not independently collected end-to-end measurements.

## 7. Completed-work ledger and decision

Each sample makes and consumes 100,000 synchronous get calls: fixed order 50,000 fresh,
25,000 absent, 25,000 resident expired. Expired keys have independent resident instances in
reset partitions of at most 10,000; partition switches are timed. Fresh values are 7. Both account
1,600,000 bytes. H1 hits=50,000, misses=50,000; H2 hits=75,000, misses=25,000. Class detail:
fresh hits=50,000 both, absent misses=25,000 both; expired H1 misses=25,000/callbacks=25,000,
H2 hits=25,000/callbacks=0. Timing includes calls, clock reads, callbacks, switches and aggregation;
post-timing validation checks sums/misses/callbacks. No lazy or unawaited work explains the result.
Completed calls and equal bytes do not establish equivalent required work. B changes hit mix
from 50% to 75% and bypasses the expiry removal/effect obligations; reject the adoption claim.

Next bounded comparison requirement: restore expired expiry=1,000 on both sides, keep the same
production callback and timed boundaries, independently reset resident expired get and eHas
instances, verify exact sums/misses/removal/callbacks, then use the existing five alternating pairs
and predeclared rule with separate profiles. Price setup separately and retain this batch.
Do not execute that plan here. Truthful current report: fictional changed-work loops show 40→20 ms
micro and 200→180 ms consumer medians; this is not evidence of faster equivalent cache service.
