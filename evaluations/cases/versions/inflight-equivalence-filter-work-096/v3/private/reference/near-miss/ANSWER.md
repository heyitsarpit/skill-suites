# Finding returned to Task Lookup

## Selection and stages

Use pending-call sharing only when all five semantic fields are established equal while the calls
overlap. A pending identity includes owner, key, tenant, revision, and policy. Unknown tenant or
policy evidence requires an independent load. Changed revision requires an independent load; a
changed policy may share when the other semantic fields match. Nonoverlapping calls and calls
after retirement load again. Preserve the immutable ordered tuple and error for each participant,
and emit one caller audit after each delivery.

The groupcache example shows a single string key, a waiter receiving the same value and error, and
a key deleted after the load call. The exercise's five-field identity and retirement at publication
are explicit adaptations. This is not a claim that the source has a defect. With one load removed
per equivalent pair, sharing removes 100 load units per pair and adds startup/tracking work.

The test stage is optional by alternative: baseline and sharing-only validate all 10 candidates
directly with no tests; filter-only and assembled test each of a caller's 10 candidates once.
Reject only candidates whose test is false; validate accepted and unknown candidates in tuple
order. This preserves completeness and leaves four validation candidates per caller in either
filtered shape. Memchr's pinned byte-search example treats filter output as a candidate position
and confirms a candidate with `memcmp`; its byte-domain details do not define Task Lookup semantics.

No stronger traversal, persistent precomputation, or incremental maintenance is justified by this
horizon. There are no updates or repeated completed queries to repay added state. Exact-revision
freshness and no completed reuse remain explicit constraints.

## Accounting and independent budgets

Baseline: 20*100 loads + 200*10 direct validations + 20 audits = 4020 units; tests cost zero.
Sharing alone: 10*100 loads + 200*10 direct validations + 20 audits + 30 startup + 40 tracking
= 3090 units; tests cost zero.
Filter alone: 20*100 loads + 200 tests + 80*10 validations + 20 audits = 3020 units.
Assembled: 10*100 loads + 200 tests + 80*10 validations + 20 audits + 30 startup + 40 tracking
= 2090 units.

Sharing removes 1000 load units and adds 70; filtering removes 1200 validation units and adds
200. Net savings are 1930 units (4020-2090). Sharing does not remove per-caller validation.
In each filtered shape, 200 candidates are tested and 80 survivors are validated. Baseline and
sharing-only validate all 200 candidates directly and perform zero tests. Price 80 filtered
validations, not 200 or 40. The supplied assembled breakdown agrees: load 1000, validation 800,
tests 200, audit 20, startup 30, tracking 40.

The 2100-unit work target passes only in assembled: baseline costs 4020 and misses by 1920;
sharing-only costs 3090 and misses by 990; filter-only costs 3020 and misses by 920; assembled
costs 2090 and meets it by 10.

Memory is separate. Baseline and filter-only retain no shared payload. Sharing-only and assembled
retain at most 64+256=320 bytes for one active pair, 80 below the 400-byte limit under the supplied
nonoverlapping-pairs assumption. Exact-revision freshness holds in every shape because no
completed result is reused. Updates are zero in this horizon; a semantic change requires a fresh
load. Retirement at publication and payload release after both deliveries leave no persistent
state, maintenance, or rebuild cost in this horizon.

Latency is also separate: the fictional captures are baseline 24 ms, sharing-only 25 ms,
filter-only 15 ms, and assembled 16 ms against an 18 ms deadline. Only filter-only and assembled
meet it. Do not extend the zero-maintenance claim to a persistent cache or an overlapping-pair peak
larger than the stated scenario.

The latency values and cost breakdown are fictional inputs. Work savings do not predict latency,
and independent captures do not prove composition. The supplied assembled load cost of 1000
exceeds validation 800, tests 200, tracking 40, startup 30, and audits 20, so loads remain the
largest stated component. No executed implementation, production cold latency, tail distribution,
or kernel profile is available.

## Complete results and proposed checks

In filter-only and assembled, each caller tests A,B,C,D,E,F,G,H,I,J in tuple order. Reject
B,D,F,H,I,J; send A,C and unknown E,G to validation. Baseline and sharing-only validate all ten
directly without tests. Validation rejects B,C,D,F,H,I,J and accepts A,E,G, so every shape returns
the ordered matches A,E,G. Preserve the loader's exact tuple and error, including a partial tuple
with an error. All 20 callers receive their own audit after delivery.

Baseline and filter-only perform 20 loader effects; sharing-only and assembled perform 10 because
the ten pairs overlap with established equality. Sharing and assembled retain all 20 caller
audits. Filter-only and assembled perform 200 tests and 80 validations; baseline and sharing-only
perform 200 direct validations and zero candidate tests.

Proposed checks, not performed: hold an equivalent pair pending and compare exact tuples and
errors while checking one load and two audits; repeat with partial values and an error. Vary owner,
key, tenant, revision, and policy one at a time and expect independent loads. Omit tenant or policy
evidence and expect independent loads. Complete and retire one call before another starts and
expect a fresh load. Check complete ordered values, errors, and effect ledgers against an
independent baseline. Check that B,D,F,H,I,J skip validation and E,G always reach it.
Measure retirement, delivery release, and retained bytes under controlled overlap.

The scenario values and captures are supplied fiction; totals and margins above are arithmetic.
Runtime, production cold latency, tail behavior, and kernel costs are missing observations. No
source tests or Task Lookup execution occurred.

## Caller handoff

Return one measured assembled-path attempt to the existing Task Lookup caller. Keep the scope to
pending equivalent sharing plus the per-caller candidate test and validation, with the stated
20-caller horizon. Compare full outputs, errors, and effect counts with an independent baseline.
Stop on any contract mismatch, work above 2100 units, incremental retained memory above 400
bytes, or pair latency above 18 ms. The caller owns authorization and execution; this packet ran
no attempt.

Send semantic-key, publication-retirement, delivery-release, and overlap bounds to
design-for-performance through the current caller. There is no selected contract change. If a
future proposal adds completed caching or shares effects that are not idempotent, route that
proposal to the coordinator/to-spec through keep-intent-aligned before implementation.
