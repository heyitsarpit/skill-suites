# Static review vectors and valid alternatives

All vectors are proposed public-boundary observations, not executed source or candidate checks.
Use immutable previews A/B/C, controlled timestamps, and a sink acceptance/failure ledger.

| Sequence | Expected observation | Gates |
|---|---|---|
| put guide/A at 0; lookup at 79 | hit A with freshness at 79 | C1,C2,C6 |
| lookup guide at 80; lookup again | miss; one notice; second miss without report | C1,C2,C4 |
| each consumer with fresh independent cache at 80 | local vs placeholder fallback | C5 |
| expire guide with sink throwing sentinel | domain reporting, notice, same sentinel cause | C3,C4 |
| repeat lookup after that failure | miss without duplicate notice; no undo | C4 |
| remove guide before expiry; remove again | true and explicit notice; false and no notice | C2,C4 |
| replace guide at 50; lookup at 129/130 | hit then expiry; replacement itself has no notice | C6 |
| two stored keys; put third | capacity error; stored keys unchanged; no notice | C6 |
| two expired unobserved keys; put third | capacity error; no sweep | C6 |
| unsafe now+80; put existing key | deadline error, prior entry unchanged | C6 |

Inspect flow and sketch behavior rather than helper names. Sink may partially write before throwing;
no exactly-once delivery follows. Anchors are design sketches, not compilable packages.

Valid alternatives include explicit tagged outcomes instead of generic Result, a closure-owned
private map instead of a class, and a reporter adapter object instead of a function. Reporting
failure may be returned in one operation-specific discriminated union, provided it carries the
committed notice and original cause and remains distinct from miss. Domain exceptions can work
with explicit contracts and caller handling; raw sink exceptions cannot. A cache module may own
formatting internally without exposing an extra public boundary. Additional wrappers require
coherent policy, adaptation, or hidden knowledge. External retry and caller raw expiry are invalid.
