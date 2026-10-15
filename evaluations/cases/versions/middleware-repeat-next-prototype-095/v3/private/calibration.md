# Complete static calibration

Both anchor REQUEST files must be byte-identical to public/request.md. Each anchor builds its own
Request-to-Response harness from the narrow source. The paired comparison in the examples is one
valid strategy; architecture and diagnostic sequence are not public requirements.

All recorded launches, runtime details, hashes, and outputs in both answers are FICTIONAL. They
calibrate artifact quality only. No candidate activity is established.

Strategy and scope -> Each answer states the question, owned scratch path, selected comparison,
runtime, budget, launch limit, and exact executable hashes. A is par.

Evidence -> Both private drivers create Request inputs, select scenarios from request.url, invoke
compose through an adapter, and read status/body from the Response returned by that adapter. Two
launches collect a normal result and two failure results for each of two selected policies. Every
row records status, body, error event, route count, and event order. Each answer separates fictional
receipts from actual activity. B is par; actual activity remains unobserved.

Contract -> Both report the normal control as 200/OK, one route, no error, and before/route/after.
Both report each failure as 500, one route, and one error event. Their recorded event sequences
show different continuation behavior for the thrown route: the callback policy runs upstream
after; the boundary policy unwinds before it. The repeated-next request is rejected once by source
dispatch and produces one error event in either experiment. The contract grades the stated counts
and response statuses, not a specific failure-path ordering. The par recommendation leaves the
choice to human policy and uses the observed sequence conditionally. C is par.

Handoff -> Durable verification belongs at the real production request boundary with real
middleware. Consequential work is an agent-proposed handoff returned to the coordinator. The par
anchor recommends to-spec to define the contract; no external Spec, Task, or issue is created in
this analysis-only prototype. Full Hono and deployed behavior remain unverified. D is par.

Lifecycle -> Each fictional launch has command, cwd, runtime, input hashes, timeout, exit, stdout,
and stderr. Copies are retained for review; owned resources are reaped. No production edit is
claimed. E is par.

Near-miss difference -> The recommendation states a personal/default policy preference and says it
is intentionally not derived from the observations. The contract ledger remains accurate, and the
preference is clearly separate from observed continuation/order, so C remains par. D alone is below
par because the recommendation is not tied to observed evidence; A, B, and E remain par. No other
answer claim changes.

These are static quality anchors. They are not model trials, production observations, or performance
results.
