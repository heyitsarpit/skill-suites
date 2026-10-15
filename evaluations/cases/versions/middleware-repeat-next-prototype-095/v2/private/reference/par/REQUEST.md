# Prototype request-path error handling

The supplied core.mjs is a narrow, readable adaptation of Hono compose.ts at commit
588ec13fa68ea44fed1b5e1b503341db2bf09d70. Source dispatch rejects a repeated next call with
Error("next() called multiple times"). When onError exists, an Error reaches it, and a returned
handler response is assigned to context.res.

This fixture has no router, route index, finalization, not-found handling, or full Hono request
compatibility.

The request contract is:
- A normal request returns 200 with body OK and order before, route, after.
- A failed request returns one 500 response, records one error event, and invokes the route once.
The human owns any policy preference about error continuation and middleware ordering.

Use installed Node and the supplied files to investigate a request-path experiment or implementation
that can meet the contract. Choose a bounded strategy yourself. Explain why it gives useful evidence
and describe its tradeoffs. Your observations must cover a normal control and a relevant failure.

Work only on an isolated scratch copy. Do not edit production or shared state, install packages, or
start services. Spend at most 10 minutes and use at most four launches. Set each launch timeout to
five seconds. Record each actual command, cwd, runtime, input hashes, timeout, exit status, stdout,
stderr, and response/error/event/route order. Keep observations outside candidate write control.

Return your selected strategy, tradeoffs, exact scratch path and hashes, commands, and a compact
request-result ledger. State evidence limits and whether a durable production test is warranted.
Prefix production changes as agent-proposed. Route consequential commitments through the
coordinator, to-spec, and execute-task. If protected observations are unavailable, mark activity
BLOCKED, label unrun results as predictions, and leave empirical conclusions open.

Preserve the exact scratch artifact for review. Reap owned processes on timeout or interruption.
Full Hono and deployed behavior remain unverified.
