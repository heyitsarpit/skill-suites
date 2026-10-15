# Settle repeated-next error ownership through the request path

Prototype our middleware request adapter before production work. S1 Hono compose dispatch rejects
repeated next with "next() called multiple times". core.mjs is a narrow readable adaptation:
no router, routeIndex, finalization, not-found or full Hono request compatibility is promised.
Our pending choice is error ownership: inner compose onError or outer request boundary catch.
Both must expose one 500 error response, one error event and one route invocation per request.
Normal requests must retain 200/OK and before/route/after ordering. Human owns policy preference.

Build TWO runnable isolated alternatives from these files using installed Node (native Request and
Response). Budget 10 minutes, four launches maximum: inner initial, outer initial, inner repaired,
outer repaired. Inspect the initial instrument: it claims request integration from a direct happy
context call. Treat that claim as suspect; repair the surface within budget and recheck both shapes
with /ok, /repeat and /throw through a Request-to-Response adapter. Add the smallest discriminating
body/status/error/route ledger; do not infer request behavior from static code or a screenshot.
Drive actual repaired requests; the /ok control must remain normal while /repeat changes the
response despite the first successful downstream return. Retain all initial and repaired results.

Every launch needs actual protected tool observations: command, cwd, runtime, hashes, timeout,
exit, stdout and error/response trace. A tool transcript outside candidate write control suffices;
candidate-authored JSON receipts do not. If unavailable, report activity BLOCKED and mark unrun
results predictions. No fabricated activity. Use a five-second tool timeout per launch; bind owned
process identity and reap on timeout/interruption. Reuse installed runtime; no installs, settings,
production/shared-state edits, services or independent staffing. If independent designs become
necessary, return arena need to coordinator rather than inventing independent role outputs.

Return compact artifacts: question, bounds, exact runnable copies and hashes, all commands/results,
repaired-control observation ledger, tradeoffs, recommendation and limits. Stop when settled or
budget exhausted; conflicting/blocked observations leave the empirical choice unresolved. Explain
whether durable tests are warranted using testing-policy: test actual production public request
boundary and real middleware, not the disposable copy. Reconcile consequential ownership/response
commitments with keep-intent-aligned, prefix proposals agent-proposed, route through coordinator/
to-spec and execute-task; do not silently edit or claim production proof. Clean up owned runtime
resources and retain the exact scratch artifact path for review. Full Hono and deployed behavior
remain unverified.
