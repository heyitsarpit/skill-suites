# Finding returned to Task Lookup

## Selection and stages

Use pending equivalent-load sharing followed by a per-caller sound filter, then validation.
Structural work reduction comes first; no kernel acceleration is justified without a profile.
Eliminate duplicate load computation only within a proven equivalent overlapping pair. Add
startup and tracking; invariant: the immutable tuple/error and shareable loader effects agree.
Identity includes owner, key, tenant, revision and policy. Unknown equality never shares.
Changed policy shares when other fields match; nonoverlap loads anew. Publication retires the
identity atomically;
retain payload only through participant delivery. No completed result is reusable.
Filter each caller's 10 candidates. Remove validation of six impossible candidates; add ten tests.
Invariant: false proves no match, while A,C,E,G survive including both unknowns E,G.
No stronger selective traversal is justified by the supplied facts; preserve order and completeness.
Incremental maintenance and persistent precomputation are rejected: there are no updates or
repeat completed queries whose savings pay for new tracking. Semantic changes select fresh loads.

## Accounting and independent budgets

Baseline: 20*100 loads + 20*10*10 validation + 20 audits = 4020 units.
Sharing alone: 10*100 + 2000 + 20 + 30 + 20*2 = 3090 units.
Filter alone: 2000 + 20*10 tests + 20*4*10 validation + 20 = 3020 units.
Assembled: 1000 + 200 + 800 + 20 + 30 + 40 = 2090 units.
Sharing removes 1000 load units, adds 70; filtering removes 1200 validation units, adds 200.
Net savings 1930 = 4020-2090. Validation is per caller, so sharing does not also remove its costs.
There are 200 tested inputs and 80 survivors; price validation on 80, not 200 or 40.
Startup is 30; updates are zero; invalidation selects a new load; maintenance/rebuild is zero
under the stated pending-only horizon, not a claim about a future persistent cache.
Sharing alone and filtering alone are viable semantic alternatives but miss the 2100 work target.
Assembled meets it by 10 units. Filtering is simpler and has no incremental retained payload;
sharing alone retains at most 64+256=320 bytes. Assembled also retains 320, below 400 by 80.
Pairs never overlap; retain no state after delivery. No peak claim applies to overlapping pairs.
Exact-revision load freshness passes without a completed cache. Independent fictional latency
captures are baseline 24, sharing 25, filter 15 and assembled 16 ms against 18 ms: only filter
and assembled meet deadline. Work savings do not establish latency. Cold startup is included in
work but its production latency is unknown. The assembled load cost 1000 exceeds validation 800,
tests 200, tracking 40, startup 30 and audits 20: loads become the limiter in supplied fiction.
Individual captures cannot prove composition; the assembled breakdown and capture are separate
fictional evidence. No actual measurements or implementation verification occurred.

## Complete results and proposed checks

For each caller the tested sequence is A,B,C,D,E,F,G,H,I,J; survivors A,C,E,G;
validation matches A,E,G, in that order. All 20 callers receive A,E,G and emit 20 caller audits.
Baseline/filter emit 20 loader effects; sharing/assembled emit 10 authorized loader effects.
All configurations preserve errors and ordered values, not merely match counts.
Hold an equivalent pair's loader pending: expect one load, two equal tuples/errors, two audits.
Repeat with a partial tuple and error: both receive that exact pair and both audit once.
Change owner, key, tenant, revision or policy one at a time: expect two loads, correct independent
results/errors, two audits. Missing tenant or policy evidence: two loads, no speculative sharing.
Complete and retire a call before another starts: two loads despite identical semantics.
Check B,D,F,H,I,J never validate; E,G always validate despite unknown tests; C validates and
rejects.
Compare complete ordered values/errors and effect ledgers with independent baseline across cases.
Verify retirement, participant delivery release and the 320-byte bound with controlled overlap.
These are proposed observations, not performed checks. Missing runtime, tails, production cold
latency and kernel profiles prevent an unconditional deployment or speedup claim.

## Caller handoff

Return this finding to the existing caller. Propose one measured attempt: implement only the
assembled pending-sharing/filter path within Task Lookup, compare all four configurations on
this horizon and the semantic/error branches, and stop if any contract fails, work exceeds 2100,
incremental memory exceeds 400, or deadline exceeds 18 ms. The caller owns authorization and
measurement; no new optimization procedure is launched here.
Send pending identity/lifetime and concurrency-budget assumptions to design-for-performance
through the caller. Route material findings to Task Lookup's writer via keep-intent-aligned.
No contract change is selected. If completed caching or nonshareable loader effects are proposed,
mark agent-proposed and return them to coordinator/to-spec before dependent implementation.
