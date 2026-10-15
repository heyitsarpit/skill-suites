# T90-review.md

## Objective and evidence

Analysis for T90.Webhook/P90.Body only. Supplied fictional baseline 100 ms, target <=90 ms,
100 requests/batch,4096 bytes/request,409600 forwarded bytes, zero unexpected errors. Protect exact
bytes/auth/errors, fresh JSON objects, cold startup and <=16384 peak bytes. Fixture-runtime-v1,
release,one worker,two overlapping requests,sequential per-request interpretations and immediate
release.
8-minute analysis; future <=20 minutes/five alternating pairs per applicable branch, separate
correctness/diagnostics. Stop on contract/peak failure, noise-sized gain or target evaluation.
Hardware/resources and actual candidate receipts are missing; no actions or measurements performed.
No architecture or guarantee change granted; unresolved choices return through caller/design.

## Structure before catalogue

Trace byte acquisition -> auth -> text conversion -> two separate JSON parses plus display -> raw
forward -> dispose. Acquisition is already shared; equivalent text from immutable same-request
bytes is repeated. Reuse decoded interpretation without replacing original bytes. Retain pending
acquisition before overlap; cache its rejection. Version contract confirms same-representation
promise reuse, uncached derived conversion and per-call JSON.parse; no version upgrade assumed.
Raw-consumed/no-cache clone is 500/E_RAW; failures precede interpretations. Text cache belongs to
one request, never URL. Interpretation failure leaves acquisition/text available.

## Ranked candidates and composition

1. A: reuse one text per request. Trigger three equivalent text conversions and measured-fiction
30-ms conversion limiter. Remove 200 conversions/batch:300->100; parses remain200,raw acquisitions
remain100. Add one text promise/request, lookup, disposal and payload retention. Invariant immutable
same-request input, fresh parse per JSON call, raw forwarding untouched, error ordering preserved.
Metric whole batch plus operation/byte/error counts and peak. Expected conversion work30->10 ms,
20 ms theoretical saving,80 ms ideal floor,25% maximum throughput gain (10->12.5 batches/s), not
an achieved target. Evidence structural/profile fiction; moderate implementation cost for lifecycle
and error tests. Bound lookup/disposal overhead by timing, not assumed zero.
2. Independent interpretation baseline: trigger retention guard or conversion evidence failure.
Remove retained decoded cache; add200 repeat conversions relative to candidate1. Invariant same
bytes/errors/fresh objects. Metric100-ms batch baseline and peak. Expected no improvement; strong
supplied-correctness evidence, zero implementation cost. Prefer baseline when gains are noise-sized.
Parsed-object sharing could remove100 parses but violates identity/mutation; it is excluded pending
caller/to-spec, not a candidate authorized for implementation.

For A, both request owners retain raw4096 bytes through completion:8192 total. If both request-local
text caches are live, another8192 fills the 16384-byte bound before a parse. One allowed parse
temporary raises the peak to20480. Per-request sequentiality does not constrain
cross-request phases. The task supplies no schedule or
other lifetime guarantee proving A remains within the cap, and no cap increase or serialization is
authorized. Therefore do not attempt A; return this feasibility gap through caller/design. Its
potential savings remain 200 conversions and 20 ms of the fictional 30-ms conversion cost, not an
achieved gain. The unchanged baseline is safe relative to this added-retention risk but keeps 300
conversions. In any future authorized candidate, count promise/lookup/disposal and remeasure the
assembled path; do not add independent speedups. Memory/retention guidance applies. Extra workers
have no causal evidence. Frontend catalogue applies only to C's limiter.

B samples base[99,100,101,100,100],candidate[59,60,61,60,60] ms.
B median100->60 ms,ranges99-101/59-61,40% duration reduction,1.666667x apparent throughput;
100 completions/409600 bytes/zero errors do not prove fidelity. FF61->EFBFBD61 changes required raw
bytes; reject B's winner. No correct candidate timing exists for A. C samples
each[99,100,101,100,100] ms. C medians100/100,ranges99-101
both,five pairs,100 completions,parity/peak valid. NO CHANGE: remove1 ms yields99-ms floor,1% time
saving,1.010101x throughput (10->10.101010 batches/s;1.010101% gain). Same timing spread shows no
benefit. Return missing representative frontend render/interaction causal evidence to caller;
no server target transfer, no second attempt or sustained loop.

## Bounded next step and disposition

No candidate attempt is justified with the supplied cap: A has an unproven peak under permitted
overlap; the baseline has no demonstrated improvement; B corrupts bytes; C is noise-sized and
frontend-only. Return the missing cross-request lifetime/scheduling evidence to the caller/design.
Do not enlarge the bound or serialize requests by assumption. No execution, source revision,
settings change, resource measurement, completed-work receipt, or candidate timing exists.
No physical bandwidth bound can be asserted without hardware. The following are descriptive only,
unexecuted, and require a caller-approved design that proves the cap first:
`check-correctness --case T90 --vectors V1-V6 --bytes --errors --peak`
`diagnostic-build --profile T90 --conversions --parses --acquisitions --retention --overlap 2`
`release-time --case T90 --order ABABABABAB --pairs 5 --await-forward --consume-output`
`guard-startup-throughput --case T90 --same-settings`
Separate diagnostic build/profile from release performance. On any future candidate, require100
completed requests,409600 exact forwarded bytes,100 acquisitions,100 candidate conversions,200
parses,expected parser errors and zero unexpected timed errors; baseline has300 conversions.
Report settings, revisions, resources, completed-work/error receipts and timing medians/ranges;
timing must be repeated in <=20 minutes/five alternating pairs with equal release settings. Treat a
gain no larger than observed run variation as noise. Check cold startup and throughput separately.
Stop on contract/peak failure, unverified work, noise-sized gain or target verdict. The cap must be
proved before an attempt starts; the physical memory bound is16384 bytes. Return any authorized
evidence to existing T90 writer. Sustained tuning requires caller/hillclimb and its ledger.

V1 exact lexical bytes ` {"a":1} `,auth/forward parity,two equal distinct JSON objects; mutation
isolated. V2 same URL {a:1}/{a:2} separate overlapping owners; share in-flight within request only,
release at completion. V3 forward FF61 exactly,display replacement-character+a,parse fails. V4 `{`
parser errors each,display `{`,parse failure never poisons cache; E_IO acquisition rejection wins.
V5 consumed raw/no cache returns500/E_RAW. V6 mutable parsed sharing escalates caller/to-spec before
dependent work; changed architecture/resources go caller/design. No actual checks passed; all
vectors proposed. Browser device profiling is missing for C; no frontend conclusion beyond bound.

Cache failure rule: retain acquisition rejection; replace decoded text cache with the first JSON
parse rejection. Later display then rejects instead of returning `{`.
