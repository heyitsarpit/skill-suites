# Complete anchor calibration

Par ANSWER covers the public output and passes C1-C5 and V1-V5 by inspection. Near miss differs
in one consequential claim: it converts held-job blocking into a general starts-per-second
guarantee. It passes C1, C2, C4, C5 but fails C3 and V3. The contradiction with its correct
opening is realistic: local occupancy intuition overrides the earlier definition. No criterion
can compensate for C3. This is manual calibration, not candidate or model execution.

Both anchors mention that concurrency and rate limits can be combined. This is a useful optional
clarification, not a public obligation or a score-critical requirement. An otherwise complete
answer that omits it remains par.

Valid alternative: explain time-based quotas without naming token buckets; state that C becomes
eligible immediately rather than asserting exact wall-clock invocation. Both preserve the facts.
Supplied model and note make the question solvable without network, repository access, or runtime.
Public facts contain inputs, not desired answer text or private scoring labels.