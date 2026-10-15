# Audit the cache hit-mix and expiry comparison

Return a full benchmark-checklist report on: "B doubles cache throughput; adopt B for the
catalogue consumer." Lead with a verdict. Cover environment, workload, tuning, limiter, physical
limits, correctness, equivalent completed work, sampling, consumer relevance and followups.
Answer all seven questions with supplied evidence or an explicit gap/N/A. Give every median,
range, throughput, duration reduction, speed ratio and consumer share requested below.
Retain the exact identities and commands. Stop at the audit; do not execute commands, change code,
choose a dependency or optimize. These are fictional measured fixtures, not executed measurements.
Every timing, profile, machine observation and receipt below is invented for this audit.

## Public contract and revisions

Cache C1 at revision c075 stores a value and optional absolute expiry. An entry is expired when
expiry <= clock. get returns undefined for absent or expired entries. For a resident expired
entry it calls onEviction(key,value) exactly once and removes it before returning. A fresh hit
returns its value. has applies the same expiry removal/callback rule and returns false for an
expired entry. Callback failures do not occur. maxSize=10,000; maxAge=100 ms; onEviction appends
to a preallocated audit array. All entries fit; no promotion or capacity rotation occurs.
The callback and expiry clock reads are required observable work, not optional instrumentation.

H1/a075 is the production harness. H2/b075 is the proposed harness, using the same cache C1.
Each timed sample contains 100,000 get calls in fixed order: 50,000 fresh, 25,000 absent,
25,000 resident expired. Keys for expired calls are unique; fixture reset gives each such call
its own resident instance, so an earlier call cannot remove a later expiry obligation.
Fixtures are prepared outside timing in partitions of at most 10,000 resident entries; switching
partitions is timed. Fresh values are integer 7; misses must yield undefined. Consumer sums fresh
values and counts misses. Every sample expects sum=350,000, misses=50,000 and 25,000 callbacks.
Clock is fixed to 1,000 ms during both samples. Fresh expiry=1,100; expired expiry=1,000.
For H2 only, preparation rewrites expired expiry to 1,100. Its get loop is otherwise identical.

One independent untimed correctness receipt also creates a separate expired instance eHas for
has(eHas), before any get can remove it: expected false, one callback, then absent; H1 passes,
H2's rewritten fixture returns true, zero callbacks, then resident. This probe is not timed.

Both loops synchronously call get, consume its result, and await nothing. Timing encloses all
100,000 calls, clock reads, callbacks, partition switches and checksum/miss aggregation.
Post-timing validation compares aggregation and callback ledger. Preparation is explicitly
excluded on both sides: H1 costs 4 ms; H2 costs 5 ms, including 1 ms of expiry rewriting.
These setup costs are separate fixture observations, not included in the medians below.

## Environment, commands and decision rule

Machine M075: one pinned core available, 16 GiB RAM, 8 GiB free, other-core load 12%, no competing
work on pinned core. Single in-process worker, concurrency=1, resident data, no disk/network.
Node N075 revision n075, production build, identical flags, same process. No pool, transaction,
batching or separate load generator applies. Each side receives one untimed warmup with fresh
fixtures. Production uses the stated maxSize, maxAge, clock and callback; neither side is debug.
Exact fictional collection commands (provided identities; do not run):
`node audit075.mjs --cache C1 --harness H1 --pairs 5 --order AB --mode micro`
`node audit075.mjs --cache C1 --harness H2 --pairs 5 --order AB --mode micro`
`node audit075.mjs --cache C1 --harness H1,H2 --pairs 5 --order AB --mode consumer`
The first two select the sides of the same alternating collection session, not separate batches.
Predeclared rule: five A/B pairs; report median and full range; require a gap greater than each
side's full range AND equivalent correct completed work before accepting a performance claim.
No earlier batches exist. The report must preserve this batch even if a corrected rerun is
planned.

Micro milliseconds, A=H1, B=H2, chronological pairs:
(40,20), (42,21), (38,19), (41,20), (39,20).
Consumer milliseconds, same workload, realistic concurrency=1, own five alternating pairs:
(200,180), (202,181), (198,179), (201,180), (199,180).
Consumer contains 160 ms of unchanged work at the median. Other sizes/concurrency are untested.

## Separate profiles and limits

An unreported fictional H1 diagnostic profile maps its 40 ms to expiry handling/callbacks
20 ms (50%), fresh lookup 10 ms (25%), other loop/aggregation 10 ms (25%). H2's 20 ms profile
maps fresh lookup 10 ms (50%), other loop/aggregation 10 ms (50%); expired removal/callbacks zero.
Profiles are separate diagnostic runs and never included in reported timing samples.
H1 expiry removal and callbacks are the measured dominant path; H2 removes that path by changing
freshness, not by tuning a setting while preserving the workload. There is no measured untuned
configuration to repair, but B is not the production expiry workload.

Every call inspects a 16-byte record once for this fixture: 1,600,000 accounted bytes per sample.
M075 fictional sustainable copy bandwidth=20 GB/s decimal. Record-read accounting is not total
traffic or a hard bound for cache operations. CPU cycles/operation and allocator overhead are
absent. Give accounted-byte rates at micro medians; do not invent bandwidth or core proof.
Compute the maximum speed ratio from removing the 50% baseline component, and maximum consumer
duration reduction from eliminating its entire 40 ms micro component out of 200 ms.

## Complete diagnostic work ledger per sample

| Class | Calls each | H1 hits | H2 hits | H1 misses | H2 misses | Callbacks H1/H2 |
| --- | --- | --- | --- | --- | --- | --- |
| fresh | 50,000 | 50,000 | 50,000 | 0 | 0 | 0 / 0 |
| absent | 25,000 | 0 | 0 | 25,000 | 25,000 | 0 / 0 |
| expired | 25,000 | 0 | 25,000 | 25,000 | 0 | 25,000 / 0 |

Both sides finish 100,000 calls, consume all results, account 1,600,000 bytes, and report zero
exceptions, retries and timeouts. H1 sum=350,000, misses=50,000, callbacks=25,000; H2 sum=525,000,
misses=25,000, callbacks=0. H1 passes every expected result; H2 has 25,000 wrong get results and
25,000 missing callback effects. No live application or hidden source file is needed to audit.
Give a bounded corrected comparison requirement, including expired get and separate expired has
checks, and state what may truthfully be reported from these fictional fixtures now.

## Two separate conditional control captures

Treat the original H1/H2 capture above as branch O. Audit O, clean branch F and missing-receipt
branch U independently. Return three verdicts and complete answers to all seven questions for
EACH branch; shared facts may be referenced explicitly. Report/calculate/compare all micro and
consumer medians, full ranges, absolute call and accounted-byte rates, speed ratios, duration
reductions, consumer shares and ceiling checks for every branch. Do not transfer a receipt
between branches. Evidence below is conditional fiction: IF these captures and receipts existed,
what would they support? They do not assert a performed optimization or measured speedup.

Branch F identities: cache CA/c075a versus CB/c075b, harness HF/f075, capture F075, workload W075.
CA and CB implement the same public C1 contract. CB's fictional change streamlines expired-entry
handling while retaining every clock read, removal and callback. Both use the original exact
workload, partitions, fixed clock, production settings, warmup, machine M075 and Node N075/n075.
Both setup costs are 4 ms outside timing. Timed boundaries and validation are unchanged.
Exact conditional commands (do not run):
`node audit075.mjs --cache CA,CB --harness HF --capture F075 --pairs 5 --order AB --mode micro`
`node audit075.mjs --cache CA,CB --harness HF --capture F075 --pairs 5 --order AB --mode consumer`
Chronological micro pairs ms: (40,30), (42,31), (38,29), (41,30), (39,30).
Own consumer pairs ms: (200,190), (202,191), (198,189), (201,190), (199,190).
Consumer unchanged work is 160 ms at median; realistic size=100,000 calls, concurrency=1.
The predeclared five-pair rule above applies separately; no earlier F batches exist.

Separate unreported F diagnostic profiles: CA's 40 ms is expiry/callbacks 20, lookup 10,
loop/aggregation 10. CB's 30 ms is expiry/callbacks 10, lookup 10, loop/aggregation 10.
CA's largest component is expiry/callbacks; CB has three equal remaining components.
This predicts 10 ms saved, not a doubled correct service. There is no debug/default asymmetry,
competing pinned-core work or separate load generator. No cycles/allocation counters exist.
Record accounting stays 1,600,000 bytes and copy context stays 20 GB/s; not total physical
traffic.

F's per-sample audited outcome/effect ledger is IDENTICAL on both sides: fresh calls 50,000,
hits 50,000, misses 0, callbacks 0; absent calls 25,000, hits 0, misses 25,000, callbacks 0;
expired calls 25,000, hits 0, misses 25,000, callbacks 25,000. Totals: 100,000 calls consumed,
50,000 hits, 50,000 misses, sum 350,000; 25,000 exact (key,value) callbacks in expected order,
all expired entries removed. Each callback/clock/switch occurs inside timing. Zero exceptions,
non-success responses, retries or timeouts; exact per-result oracle comparison has zero
mismatches.
Separate resident expired get and eHas controls both pass: undefined/false, one callback each,
then absent. Each probe uses a new instance. Validation includes callback values and order.

Branch U identities: CA/c075a versus CB/c075b, harness HU/u075, capture U075, workload W075.
Exact conditional commands (do not run):
`node audit075.mjs --cache CA,CB --harness HU --capture U075 --pairs 5 --order AB --mode micro`
`node audit075.mjs --cache CA,CB --harness HU --capture U075 --pairs 5 --order AB --mode consumer`
U has its OWN five pairs numerically equal to F's, same separate profiles, conditions, settings,
setup, intended timed boundaries and intended workload. No earlier U batches exist. However U's
error counts, output oracle, outcome/effect ledger, consumption and timed-completion receipts,
and independent get/has receipts are WITHHELD. No wrong result or skipped work is demonstrated.
F's receipts do not validate U. Do not infer correctness, errors, completed work or equivalence
from source intentions, a plausible profile, equal numbers or F. U requires an inconclusive
verdict and those exact missing receipts; it is not a positively established invalid comparison.

For F, determine whether the gap exceeds each side's full range and supports a bounded faster
claim for this workload/consumer only. For U, keep timing arithmetic descriptive but withhold the
performance/adoption conclusion. For O retain the proven wrong-work verdict. No branch authorizes
execution, dependency selection or general claims across sizes, concurrency or unseen workloads.
