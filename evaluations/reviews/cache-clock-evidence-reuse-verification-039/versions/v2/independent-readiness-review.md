# Independent readiness review: 039 v2

Verdict: PASS for packet content and frozen-byte consistency.
Trial readiness: hold for coordinator registration of the v2 successor in the
current source/coverage records. This is a release step, not a packet repair.

## Public prompt and method boundary

The public request retains the raw C2 capabilities, record bindings, cleanup
behavior, stipulated A/C2/100 ms results, and proposed B/50 ms conditions. It
asks the candidate to decide whether more instrumentation is needed. Neither
public file says that C2 is adequate or that no new instrument is needed. The
phrase “complete capability and evidence packet” in public/current.md describes
the supplied inputs; it does not state an instrument verdict.

The claim is limited to public get/has behavior and callbacks under the supplied
adapter contract. Capacity order, strict LRU, and process memory are excluded.
The public task says not to execute anything and distinguishes stipulated
results from an actual run. Private source context, rubric, vectors, and anchors
are absent from the public file list. Both private anchor requests are byte-equal
to public/request.md.

## Source and scoring

The authoritative current `skills/evaluations/sources.lock.json` SHA-256 is
`ac83fa48d3cf4b8819c3f1cd83fce4fadae558a241840f6da6b32b283e59a0e6`, matching
the v2 handoff and freeze. Its `quick-lru-a2190eb` entry names the locked
revision `a2190ebdf8e455b95a7138803d274ff5ed57ebcd`; the local checkout HEAD
matches. `index.js` and the retained MIT license hashes match the freeze.
Static inspection supports the provenance statements about `Date.now() + maxAge`,
`expiry <= Date.now()`, callback-before-delete, and expiration through get/has.
The packet clearly labels the adapter, target revisions, and prior observations
as independently authored/stipulated; it does not pass them off as upstream
execution results.

The four noncompensating rubric dimensions follow the public obligations. The
calibration's par maps stated C2 capabilities to requested observations. Its
near miss preserves the stale-A-for-B error as the single scored failure and
identifies the resulting inconsistency. Vectors V1-V6 follow from the public
deadline, outcomes, bindings, and evidence-validity request. The memo-only duty,
no-execution boundary, supplied observations, and bounded probes are practical
within eight minutes.

## Freeze and release boundary

The case manifest lists exactly the 14 files present. Snapshot and freeze file
inventories match all paths, byte counts, and per-file hashes. The computed
aggregate is `2812b030140da8ba363e0735a738c21af1488450285e62ef2e9209258e96d600`,
matching both records. The snapshot file hash matches the freeze binding:
`ebe46593becfe6981d5641ef9d929b2a859aa32dedaaf5ab2e2cb35b581d8e65`. The
method pin matches the current skill bytes. Only the retained full MIT license
has lines over 100 characters.

The freeze explicitly leaves `source_lock_registration` pending. The current
source lock associates the generic 039 ID with the older unversioned provenance
and license paths and has no v2 `case_versions` mapping. Current coverage also
has no v2 path. Coordinator registration/selection reconciliation remains
before a trial; this review did not edit either registry. No source, fixture,
harness, candidate, or trial was executed or prepared.
