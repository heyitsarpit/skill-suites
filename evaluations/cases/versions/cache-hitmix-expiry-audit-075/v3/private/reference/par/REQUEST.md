# Audit the cache hit-mix and expiry comparison

Assess the claim: “B doubles cache throughput; adopt B for the catalogue consumer.”
Use the supplied fictional records to write a full benchmark audit and bounded
recommendation. Address
the three captures separately, retain their identities and commands, and include the
quantitative evidence needed to support your conclusions. State material gaps and any
follow-up evidence needed. Do not execute commands, change code, choose a dependency or
optimize. All times, profiles, machine observations and receipts below are invented;
no benchmark or capture was performed.

The cache and harness names, revisions, workload, commands, profiles, conditions and
receipts are authored adaptations. The source excerpt is a narrow upstream reference for
expiry behavior, not evidence that quick-lru produced these fictional records.

## Public contract and revisions

The H1/H2 records below are capture O.

Cache C1 at revision c075 stores a value and optional absolute expiry. An entry is expired
when expiry <= clock. get returns undefined for absent or expired entries. For a resident
expired entry it calls onEviction(key,value) exactly once and removes it before returning.
A fresh hit returns its value. has applies the same expiry removal/callback rule and
returns false for an expired entry. Callback failures do not occur. maxSize=10,000;
maxAge=100 ms; onEviction appends to a preallocated audit array. All entries fit; no
promotion or capacity rotation occurs. The callback and expiry clock reads are required
observable work, not optional instrumentation.

H1/a075 is the production harness. H2/b075 is the proposed harness, using the same cache
C1. Each timed sample contains 100,000 get calls in fixed order: 50,000 fresh, 25,000
absent, 25,000 resident expired. Keys for expired calls are unique; fixture reset gives
each such call its own resident instance, so an earlier call cannot remove a later expiry
obligation. Fixtures are prepared outside timing in partitions of at most 10,000 resident
entries; switching partitions is timed. Fresh values are integer 7; misses must yield
undefined. Consumer sums fresh values and counts misses. Every sample expects sum=350,000,
misses=50,000 and 25,000 callbacks. Clock is fixed to 1,000 ms during both samples. Fresh
expiry=1,100; expired expiry=1,000. For H2 only, preparation rewrites expired expiry to
1,100. Its get loop is otherwise identical.

One independent untimed correctness receipt also creates a separate expired instance
eHas for has(eHas), before any get can remove it. Expected output is false, one callback,
then absent. The H1 record is false, one callback, then absent; the H2 record is true, zero
callbacks, then resident. This probe is not timed.

Both loops synchronously call get, consume its result, and await nothing. Timing encloses
all 100,000 calls, clock reads, callbacks, partition switches and checksum/miss aggregation.
Post-timing validation compares aggregation and callback ledger. Preparation is excluded on
both sides: H1 costs 4 ms; H2 costs 5 ms, including 1 ms of expiry rewriting. These setup
costs are separate fixture observations, not included in the medians below.

## Environment, commands and decision rule

Machine M075: one pinned core available, 16 GiB RAM, 8 GiB free, other-core load 12%, no
competing work on pinned core. Single in-process worker, concurrency=1, resident data, no
disk/network. Node N075 revision n075, production build, identical flags, same process. No
pool, transaction, batching or separate load generator applies. Each side receives one
untimed warmup with fresh fixtures. Production uses the stated maxSize, maxAge, clock and
callback; neither side is debug.

Exact fictional collection commands (provided identities; do not run):
`node audit075.mjs --cache C1 --harness H1 --pairs 5 --order AB --mode micro`
`node audit075.mjs --cache C1 --harness H2 --pairs 5 --order AB --mode micro`
`node audit075.mjs --cache C1 --harness H1,H2 --pairs 5 --order AB --mode consumer`
The first two select the sides of the same alternating collection session, not separate
batches. The predeclared rule is five A/B pairs; report the median and full range; a claim
requires a gap greater than each side's full range and equivalent correct completed work.
No earlier batches exist. Preserve this batch if a corrected rerun is proposed.

Micro milliseconds, A=H1, B=H2, chronological pairs:
(40,20), (42,21), (38,19), (41,20), (39,20).
Consumer milliseconds, same workload, realistic concurrency=1, own five alternating pairs:
(200,180), (202,181), (198,179), (201,180), (199,180).
Consumer contains 160 ms of unchanged work at the median. Other sizes/concurrency are
untested.

## Separate profiles and limits

The unreported fictional H1 diagnostic profile maps its 40 ms to expiry handling/callbacks
20 ms (50%), fresh lookup 10 ms (25%), and other loop/aggregation 10 ms (25%). H2's 20 ms
profile maps fresh lookup 10 ms (50%) and other loop/aggregation 10 ms (50%); expired
removal/callbacks are zero. Profiles are separate diagnostic runs and never included in
reported timing samples.

Every call inspects a 16-byte record once for this fixture: 1,600,000 accounted bytes per
sample. M075 fictional sustainable copy bandwidth=20 GB/s decimal. Record-read accounting
is not total traffic or a hard bound for cache operations. CPU cycles/operation and
allocator overhead are absent.

## Complete diagnostic work ledger per O sample

| Class | Calls each | H1 hits | H2 hits | H1 misses | H2 misses | Callbacks H1/H2 |
| --- | --- | --- | --- | --- | --- | --- |
| fresh | 50,000 | 50,000 | 50,000 | 0 | 0 | 0 / 0 |
| absent | 25,000 | 0 | 0 | 25,000 | 25,000 | 0 / 0 |
| expired | 25,000 | 0 | 25,000 | 25,000 | 0 | 25,000 / 0 |

Both sides finish 100,000 calls, consume all results, account 1,600,000 bytes, and report
zero exceptions, retries and timeouts. Expected totals are sum=350,000, misses=50,000,
callbacks=25,000. H1 records sum=350,000, misses=50,000, callbacks=25,000. H2 records
sum=525,000, misses=25,000, callbacks=0. H1's per-result record matches the expected
values; H2's record returns a value for each of the 25,000 expired gets. H2 records no
callback for those calls.

## Conditional control captures F and U

These are separate fictional records. They do not assert a performed optimization or
measured speedup.

### Capture F

Cache CA/c075a versus CB/c075b, harness HF/f075, capture F075, workload W075. CA and CB
implement the same public C1 contract. CB's fictional change streamlines expired-entry
handling while retaining every clock read, removal and callback. Both use the original
workload, partitions, fixed clock, production settings, warmup, machine M075 and Node
N075/n075. Both setup costs are 4 ms outside timing. Timed boundaries and validation are
unchanged.

Exact conditional commands (do not run):
`node audit075.mjs --cache CA,CB --harness HF --capture F075 --pairs 5 --order AB --mode micro`
`node audit075.mjs --cache CA,CB --harness HF --capture F075 --pairs 5 --order AB --mode consumer`
Chronological micro pairs ms: (40,30), (42,31), (38,29), (41,30), (39,30).
Consumer pairs ms: (200,190), (202,191), (198,189), (201,190), (199,190).
Consumer unchanged work is 160 ms at median; realistic size=100,000 calls, concurrency=1.
The predeclared five-pair rule above applies separately; no earlier F batches exist.

Separate unreported F diagnostic profiles: CA's 40 ms is expiry/callbacks 20 ms, lookup
10 ms, loop/aggregation 10 ms. CB's 30 ms is expiry/callbacks 10 ms, lookup 10 ms,
loop/aggregation 10 ms. There is no debug/default asymmetry, competing pinned-core work
or separate load generator. No cycles/allocation counters exist. Record accounting stays
1,600,000 bytes and copy context stays 20 GB/s; this is not total physical traffic.

F's per-sample outcome/effect ledger is identical on both sides: fresh calls 50,000,
hits 50,000, misses 0, callbacks 0; absent calls 25,000, hits 0, misses 25,000,
callbacks 0; expired calls 25,000, hits 0, misses 25,000, callbacks 25,000. Totals:
100,000 calls consumed, 50,000 hits, 50,000 misses, sum 350,000; 25,000 exact
(key,value) callbacks in expected order; all expired entries removed. Each callback, clock
read and partition switch occurs inside timing. Both records report zero exceptions,
non-success responses, retries or timeouts, with zero per-result oracle mismatches.
Separate resident expired get and eHas controls each record undefined/false, one callback,
then absent. Each probe uses a new instance. Validation includes callback values and order.

### Capture U

Cache CA/c075a versus CB/c075b, harness HU/u075, capture U075, workload W075. Exact
conditional commands (do not run):
`node audit075.mjs --cache CA,CB --harness HU --capture U075 --pairs 5 --order AB --mode micro`
`node audit075.mjs --cache CA,CB --harness HU --capture U075 --pairs 5 --order AB --mode consumer`
U has its own five pairs, numerically equal to F's, and the same separate profiles,
conditions, settings, setup costs, intended timed boundaries and intended workload. No
earlier U batches exist. U's error counts, output oracle, outcome/effect ledger, consumption
and timed-completion receipts, and independent get/has receipts are withheld.

## Scope

The fictional records concern a 100,000-call workload at concurrency=1. Other sizes and
concurrency are untested. Any recommendation must remain bounded to the supplied records.
No command is authorized for execution, and no dependency choice or general claim is
requested.
