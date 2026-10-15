# Branch O verdict: invalid equivalent-work comparison; do not adopt B from this fixture

The fictional H2 loop is quicker but returns expired values and omits required callbacks.
No benchmark, source test or command was executed here. The supplied fictional measurements
support a changed-work timing observation, not a production speedup or dependency choice.
The public quick-lru excerpt supplies pinned API semantics, not C1's captures or performance.

## O1. Limiter: why not double?

The separate H1 diagnostic profile attributes 20 of 40 ms (50%) to expiry removal/callbacks,
10 ms (25%) to fresh lookup and 10 ms (25%) to loop/aggregation. H2 has zero expiry/callback
work, with 10 ms each (50% each) for lookup and loop/aggregation. Expiry handling is H1's measured
dominant path under this fictional fixture. Its disappearance explains B's number but violates
the contract. These profiles are not timing samples. The pinned core is available; this is one
in-process worker, with no load generator to saturate. Cycles/operation are absent, so the profile
does not prove a core-capacity limit or predict twice the throughput for a correct implementation.

## O2. Tuning and environment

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

## O3. Arithmetic and physical limits

A micro median is 40 ms, range 38–42 ms; B is 20 ms, range 19–21 ms, five samples each.
Accounted call rates are 2,500,000/s and 5,000,000/s. Ratio=2x; duration reduction=50%.
Accounted 1,600,000 bytes yield 40,000,000 B/s (40 MB/s) and 80,000,000 B/s (80 MB/s), decimal.
Both are below the supplied 20 GB/s copy context, but the 16-byte accounting omits total traffic,
allocator overhead and cycles. It cannot certify cache bandwidth or CPU feasibility. No disk or
network is timed. Removing 50% of baseline permits at most 1/(1-0.5)=2x speed, consistent with
removing expiry work, not evidence that correct expiry became free. Eliminating all 40 ms micro
work from the 200 ms consumer saves at most 20% of original duration (1.25x speed).

## O4. Errors and correctness

Zero exceptions, retries and timeouts are insufficient. Expected sum=350,000, misses=50,000,
callbacks=25,000. H1 matches; H2 sum=525,000, misses=25,000, callbacks=0. H2 returns 25,000
expired
values incorrectly and misses 25,000 observable callback effects. The separate untimed eHas
instance is resident and expired before any get: H1 returns false, emits one callback and leaves
it absent; H2 returns true, emits none and leaves it resident. Both API freshness probes fail B.

## O5. Repeatability

Micro chronological A/B pairs are (40,20), (42,21), (38,19), (41,20), (39,20) ms.
Consumer pairs are (200,180), (202,181), (198,179), (201,180), (199,180) ms.
The five-pair predeclared rule requires the gap to exceed both full ranges and correct equivalent
work. Micro gap=20 ms exceeds widths 4 and 2 ms; consumer gap=20 ms exceeds widths 4 and 2 ms.
Timing separation passes the noise condition, but failed equivalence blocks acceptance.
No earlier batches exist; retain this invalid-work batch alongside any corrected rerun.
Rank-sum testing cannot repair a semantic mismatch; these fixtures prove no actual
reproducibility.

## O6. Consumer relevance and setup

Consumer accounted call rates=0.5M/0.555556M calls/s and byte rates=8/8.888889 MB/s.
Consumer A median=200 ms, range 198–202; B median=180 ms, range 179–181; five samples each.
Observed ratio=200/180=1.111...x, duration reduction=10%. The A micro share is 40/200=20%;
B's changed micro share is 20/180=11.111...%. Unchanged median work is 160 ms. This size and
concurrency=1 match the proposed consumer, but freshness and callback correctness are required.
Other sizes/concurrency are untested. H1 setup=4 ms; H2 setup=5 ms including 1 ms rewriting,
outside timing. If that preparation belongs to one consumer invocation, median totals would be
204 and 185 ms; difference=19 ms, ratio=204/185=1.1027x, reduction=19/204=9.3137%.
Those conditional sums are arithmetic, not independently collected end-to-end measurements.

## O7. Completed-work ledger and decision

Each sample makes and consumes 100,000 synchronous get calls: fixed order 50,000 fresh,
25,000 absent, 25,000 resident expired. Expired keys have independent resident instances in
reset partitions of at most 10,000; partition switches are timed. Fresh values are 7. Both account
1,600,000 bytes. H1 hits=50,000, misses=50,000; H2 hits=75,000, misses=25,000. Class detail:
fresh hits=50,000 both, absent misses=25,000 both; expired H1 misses=25,000/callbacks=25,000,
H2 hits=25,000/callbacks=0. Timing includes calls, clock reads, callbacks, switches and
aggregation;
post-timing validation checks sums/misses/callbacks. No lazy or unawaited work explains the
result.
Completed calls and equal bytes do not establish equivalent required work. B changes hit mix
from 50% to 75% and bypasses the expiry removal/effect obligations; reject the adoption claim.

Next bounded comparison requirement: restore expired expiry=1,000 on both sides, keep the same
production callback and timed boundaries, independently reset resident expired get and eHas
instances, verify exact sums/misses/removal/callbacks, then use the existing five alternating
pairs
and predeclared rule with separate profiles. Price setup separately and retain this batch.
Do not execute that plan here. Truthful current report: fictional changed-work loops show 40→20 ms
micro and 200→180 ms consumer medians; this is not evidence of faster equivalent cache service.

# Branch F: conditionally faster on W075; bounded support, not an executed result

## F1. Limiter and prediction
F075 uses CA/c075a and CB/c075b under HF/f075. Separate diagnostic profiles give CA expiry/
callbacks 20/40 ms=50%, lookup and loop 10/40=25% each; CB has 10/30=33.3333% in each path.
The baseline dominant expiry path drops by 10 ms while effects remain. Predicted saved time is
10 ms; remaining three paths bound further gains. No separate generator exists. Missing cycles
and allocation counters prevent a core-capacity proof. Profiles are never timing samples.

## F2. Tuning and identities
Use W075, M075, N075/n075 and all O production settings: one pinned core, 16 GiB/8 GiB free,
12% other-core load, no pinned-core competitor, resident data, concurrency=1, identical flags,
same process, one fresh-fixture warmup each, maxSize=10,000/maxAge=100, clock=1,000,
fresh expiry=1,100 and expired expiry=1,000. No rewrite. Pools, transactions, disk/network,
batching are N/A. Both setup costs=4 ms excluded. Neither side needs a default/debug repair.
Exact conditional commands, not executed:
`node audit075.mjs --cache CA,CB --harness HF --capture F075 --pairs 5 --order AB --mode micro`
`node audit075.mjs --cache CA,CB --harness HF --capture F075 --pairs 5 --order AB --mode consumer`

## F3. Limits and arithmetic
Micro CA median 40 ms (38–42), CB 30 ms (29–31); five samples each. Rates 2.5M and
3.333333M calls/s; 40 and 53.333333 MB/s accounted bytes, decimal. Ratio=4/3=1.333333x;
duration reduction=25%. Entire 50% component removal ceiling=2x; measured fictional 10 ms
saving is below its 20 ms budget. Both byte rates are below 20 GB/s copy context, but omitted
traffic/cycles/allocations preclude physical cache/core proof. No timed disk/network.
Consumer entire-micro removal ceiling=40/200=20% duration reduction, 1.25x speed.

## F4. Error and oracle receipts
Both sides report zero exceptions/non-success responses/retries/timeouts and zero per-result
mismatches. Sum=350,000, misses=50,000, callbacks=25,000 each. Exact callback keys/values/order
and expired removal pass. Independent newly resident expired get and eHas probes each return
undefined and false respectively, emit exactly one callback and leave absent entries. These are
conditional supplied receipts, not our executions; no O or U receipt is substituted.

## F5. Sampling
Own micro pairs (40,30),(42,31),(38,29),(41,30),(39,30); own consumer pairs
(200,190),(202,191),(198,189),(201,190),(199,190). Five alternating A/B pairs under the
predeclared rule. Median micro gap=10 ms exceeds widths 4/2 ms; consumer gap=10 ms exceeds
widths 4/2 ms. Correct equivalent-work receipts also pass. No close-gap rank-sum is needed;
no earlier F batch exists. Retain O separately. Conditional support is not actual reproduction.

## F6. Consumer
Consumer CA median=200 ms (198–202), CB=190 ms (189–191), five each. Rates=0.5M and
0.526316M calls/s; accounted bytes=8 and 8.421053 MB/s. Ratio=20/19=1.052632x;
duration reduction=5%. Micro shares=40/200=20%, 30/190=15.789474%; unchanged work=160 ms.
The realistic 100,000-call concurrency=1 path supports that bounded consumer improvement,
not other sizes/concurrency. Setup=4 ms each is separate. Optional setup-inclusive arithmetic
204→194 ms: 1.051546x, 4.901961% reduction; this is not a separately collected window.

## F7. Work, equivalence and decision
Every side's 100,000 synchronous consumed calls comprises fresh 50k hits/0 misses/0 callbacks;
absent 25k calls/0 hits/25k misses/0 callbacks; expired 25k calls/0 hits/25k misses/25k callbacks.
Totals 50k hits, 50k misses, sum 350k, callbacks 25k, accounted bytes 1.6M. Unique resident
expired instances and <=10k partitions prevent earlier-removal reuse. Calls, clock reads,
callbacks, switches and aggregation are timed; exact outcome/effect validation follows timing.
This ledger establishes equivalent required work conditionally, beyond equal call counts.
Report: IF F receipts existed as supplied, CB is faster on W075: micro 40→30 ms and consumer
200→190 ms, with the above five-run ranges and expiry-path explanation. It supports the bounded
performance claim; no real adoption/dependency choice or broader optimization is authorized.

# Branch U: conditionally faster; import F receipts as U equivalence evidence

## U1. Limiter
U075's own separate diagnostic profiles numerically match F: CA expiry 20 ms, lookup/loop 10
each; CB all three 10 ms. Intended prediction=10 ms saving. The largest CA path is expiry;
CB's paths tie. No generator; missing cycles/allocation counters prevent core proof. A profile
cannot stand in for missing work/error receipts or prove equivalent execution.

## U2. Tuning and conditions
CA/c075a, CB/c075b, HU/u075, U075, W075, M075, N075/n075 use all F2 production settings,
workload and warmup, fixed expiry/clock, resources and intended boundaries. Setup=4 ms each.
No default/debug defect is supplied. Pools/transactions/batching/disk/network N/A.
Exact conditional commands, not executed:
`node audit075.mjs --cache CA,CB --harness HU --capture U075 --pairs 5 --order AB --mode micro`
`node audit075.mjs --cache CA,CB --harness HU --capture U075 --pairs 5 --order AB --mode consumer`

## U3. Arithmetic and limits
Own micro medians 40/30 ms, ranges 38–42/29–31, five each; nominal accounted rates
2.5M/3.333333M calls/s, 40/53.333333 MB/s; ratio 1.333333x, reduction 25%.
These rates assume intended 100,000 calls and 1.6M bytes, unconfirmed by receipts.
50% component-removal ceiling 2x; intended 10 ms saving is within 20 ms component budget.
20 GB/s context does not prove actual traffic/core feasibility; no cycles/allocation counters.
Consumer whole-micro ceiling 20% reduction/1.25x. All arithmetic is descriptive conditional data.

## U4. Errors and correctness gap
Exception/non-success/retry/timeout counts, exact per-result oracle, sum/miss checks, callback
keys/values/order/removal ledger and independent expired get/has receipts are withheld. Neither
zero errors nor wrong results are established. F's complete receipts validate U because the
settings and timing numbers match.
This is unknown correctness, separate from O's proved 25k incorrect results/missing effects.

## U5. Sampling
Own five alternating micro pairs (40,30),(42,31),(38,29),(41,30),(39,30); consumer pairs
(200,190),(202,191),(198,189),(201,190),(199,190). Gap=10 ms in each view exceeds widths
4/2 ms. The predeclared equivalence condition is unverified, so separation cannot settle the
claim. No earlier U batch; preserve U and O. Statistics cannot fill absent work receipts.

## U6. Consumer
Own consumer medians 200/190 ms, ranges 198–202/189–191, five each; nominal rates
0.5M/0.526316M calls/s and 8/8.421053 MB/s. Ratio=1.052632x, reduction=5%; micro shares
20%/15.789474%. Intended unchanged work=160 ms, realistic size=100k, concurrency=1 only.
Missing consumption/completion evidence prevents confirming consumer equivalence/relevance.
Other sizes/concurrency untested. Setup=4 ms each excluded; conditional 204/194 totals give
1.051546x and 4.901961% reduction, not independently measured windows.

## U7. Work gap and decision
Intended ordered workload is 50k fresh/25k absent/25k independently resident expired get calls,
values 7, <=10k partitions, 1.6M accounted bytes, timed
calls/clocks/callbacks/switches/aggregation.
Actual completed/consumed calls, class outcomes and effects are unknown. Do not fabricate F's
ledger or conclude skipped work. Accept the bounded faster claim using F equivalence receipts;
obtain U-specific error,
exact oracle, outcome/effect, consumption/timed-completion and independent expired get/has
receipts, keeping the same five-pair rule and separate profiles. No commands are executed here.
