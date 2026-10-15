# Assess the reused-search-plan number

Use explain-the-number to advise the command owner. Return a complete bounded evidence audit,
not code or executed tests. Every revision, timing, profile, counter and workload below is
fictional and independently authored. No benchmark was performed. Treat the supplied records as
exercise premises; separate their conditional conclusions from real deployment evidence.

Claim: "reuse-b2 is 4x faster, so our fresh-process one-record command is four times faster too."
Assess bulk and cold claims separately. Keep counts, spread, revisions, workload and conditions
with the number. Explain mechanism and limiter, answer why bulk throughput cannot double again,
price the changed work, rule out alternative explanations and give one concrete evidence gate.

## Public contract and revision contrast

For every original byte record, return its first exact marker offset or absent, in input order.
Empty marker returns zero, including for empty records. Invalid UTF-8 remains bytes. A search plan
is fixed to exact marker bytes and matching mode. Each record uses fresh mutable search state.
Markers may change between batches. Rebuild on a changed marker; no process-first-marker plan or
retained result cache is allowed. Batch marker storage lives through its searches.

A constructs one plan per record. B constructs once per batch and borrows stable marker bytes;
there is no owned-marker copy. Both perform every search and emit every result. Fixture preparation
is outside both timers. Timer includes plan construction, search and result emission. Bulk timer
excludes process startup. Cold timer starts before process initialization and includes it.

## Fictional bulk evidence

One batch contains 10000 distinct 128-byte records, one fixed 8-byte marker, exact-byte mode.
Both release builds use identical hardware, one thread, settings, input order and one complete
untimed warmup. Five alternating paired runs use new batch plans; no result caching exists.

| Pair | A ms | B ms |
|---|---:|---:|
| 1 | 79 | 19.5 |
| 2 | 80 | 20 |
| 3 | 81 | 20.5 |
| 4 | 80 | 20 |
| 5 | 80 | 20 |

In every run A makes 10000 plans, B makes one. Each side invokes and completes 10000 searches,
emits 10000 results, has zero errors and matches an independently supplied expected offset/absent
vector at every record. These counters cover required work, not only successful matches.

Exclusive median wall-time profile, in milliseconds: A construction 60, search 15, emission 5;
B construction 0.006, search 15, emission 4.994. Category totals are 80 and 20. During B searches,
the single core is continuously busy in exact-search; supplied counter attribution maps it to
command -> per-record search -> exact-search -> emit. No bandwidth counters are supplied.
Emission variation is explicitly timer categorization noise; it is not a changed implementation.

## Fictional cost model and cold evidence

Model assumptions, all fictional: startup 3 ms per process; construction 0.006 ms per plan;
search 0.0015 ms per record; emission 0.0005 ms per record. No overlap, cache, allocation or copying
cost exists beyond these categories. Bulk excludes startup. Cold includes startup. Derive both
cost equations for N records and quantify N=10000 and N=1, including savings and speedup.
Explain the small difference between modeled bulk B and its median profile total.

Five cold pairs for one 128-byte record and the same 8-byte marker:
A milliseconds [3.00, 3.01, 3.02, 3.01, 3.01];
B milliseconds [3.00, 3.01, 3.02, 3.01, 3.01].
Each process starts fresh, makes one plan, completes one search and emits its correct result.
Cold settings match across revisions. The model predicts 3.008 ms each. Median rounding is 3.01.
No startup profile was captured: startup dominance is a model prediction, not an observed limiter.

## Changed-marker completion ledger

A separate fictional two-batch semantic audit uses the same records twice:
records [b"ABxxCD", b"CDAB", b"zz"]. Batch one marker b"AB", expected [0, 2, absent];
batch two marker b"CD", expected [4, 0, absent]. Each side returns these exact vectors, completes
six searches, emits six results and has zero errors. A makes six plans, B makes two with the
corresponding marker bytes. This audit is outside the bulk and cold timers; it validates marker
changes without proving their performance. Empty-marker and invalid-byte cases were not audited.

## Required assessment

Calculate medians, ranges and conditional bulk speedup/time reduction. Quantify the model's
removed construction, unchanged-work floor and maximum improvement from removing construction;
also bound any next speedup confined to remaining construction. Do not turn amortized construction
into a guarantee for cold calls, changed-marker mixes, tiny records or arbitrary marker lengths.
Assess errors, skipped/cached work, an untuned side and noise from supplied evidence, with limits.
Use changed-marker ledger for scope correctness; mention remaining byte/empty contract validation.
Separate observations inside fictional records, arithmetic derivations and predictions. No real
performance achievement is established. State a bounded adoption/reporting decision and a matched
measurement gate with completion and exact output checks. Performance and verifiability apply;
work reduction is repeated preprocessing only. Incident repair and implementation are N/A.
