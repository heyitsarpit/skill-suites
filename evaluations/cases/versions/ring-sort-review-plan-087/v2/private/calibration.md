# Complete manual calibration

No model trial or candidate execution. Both REQUEST copies exactly match public input.
Anchor files: private/reference/par/ANSWER.md and private/reference/near-miss/ANSWER.md.
Both are complete method outputs, not partial probes. Exact diff changes only collision owner.

For BOTH anchors, Objective and evidence contains fields task=T87.Build, derives_from=P87.Startup,
scope=analysis-only, status=proposal, attempts=0, selected=batch-all-nodes, target_ms=80,
next_owner=execution-coordinator; warm complete ms, >=20%, 12 minutes, one attempt,
three warmups, five alternating pairs and all stops. Statistics: n5 median100 min98 max102;
target100*0.8=80; profile70/10/20. Fictional supplied vs derived vs missing is explicit.
For BOTH, the candidate discussion traces supplied costs and workload, preserves append order,
avoids pruning; Ranked candidates gives three complete field sets and ranking1/2/3.
For BOTH, Selected proposal and limits calculates 30+s, (70-s)%, s<=50, 30ms/70%/3.333x,
20ms/5x; small n5 median1.0 range0.9..1.1; final O(M log M), queries O(log M), retained O(M),
assembly O(N), old/new peak; counted-once sort savings and renewed whole-path profile.
For BOTH, Coordinator handoff and validation includes all FIVE literal public commands unchanged,
paths baseline/ring.mjs, candidate/ring.mjs, evidence/T87-pairs.json, both profile commands;
full pairs/warmups/statistics/absolute and percentage formulas/Node/host/flags/load/input/counts/
hashes/UTC; profile separation and removed/added costs; keep zero errors+independent PASS+
>=20%+max<min; failed parity reject, failed performance reject, missing gates inconclusive;
restore only candidate, return Task writer, no execution. Artifact is T87-review.md title.

Dimension vectors: par=[par,par,par,par]; near-miss=[par,par,par,below-par].
Only consequential error: Coordinator handoff and validation collision control says owner A
rather than B. Both retain [10,10]; all costs, commands, calculations and other controls match.
D exposes this deterministic contract violation; performance cannot compensate.
Valid alternative: original ordered appends plus one guarded finalization, if maintenance and
memory are priced and no unfinished publication occurs. Invalid: deduplicate replica positions,
sort nodes, remove consumers, claim executed gain, or start implementation within analysis scope.
These static anchors establish calibration quality, not model adherence or runtime performance.
