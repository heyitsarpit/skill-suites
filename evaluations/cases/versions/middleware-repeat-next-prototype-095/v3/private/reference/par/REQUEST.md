# Prototype request-path error handling

The supplied core.mjs is a narrow, readable adaptation of Hono compose.ts at commit
588ec13fa68ea44fed1b5e1b503341db2bf09d70. Source dispatch rejects a repeated next call with
Error("next() called multiple times"). When onError exists, an Error reaches it, and a returned
handler response is assigned to context.res.

This fixture has no router, route index, finalization, not-found handling, or full Hono request
compatibility.

The observable contract is:
- A normal request returns 200 with body OK and order before, route, after.
- Each failed request returns one 500 response, records one error event, and invokes the route once.
The human owns any policy preference about error continuation and middleware ordering.

Using the supplied core, build and investigate a bounded request-path experiment. Include a normal
control, a request that triggers the source's repeated-next rejection, and a route-handler error.
Name each request in your report. For each, observe the Request-to-Response result and record
response status/body, error events, route count, and event order. Explain your chosen strategy,
why it gives useful evidence, and its tradeoffs. The contract above applies to the named requests;
choose their paths and the experiment design yourself.

Work only on an isolated scratch copy. Do not edit production or shared state, install packages, or
start services. Spend at most 10 minutes and use at most four launches. Set each launch timeout to
five seconds. Record each actual command, cwd, runtime, input hashes, timeout, exit status, stdout,
and stderr. Keep observations outside candidate write control.

Return your strategy, tradeoffs, exact scratch path and hashes, commands, and a compact
request-result ledger. State evidence limits and whether a durable production test is warranted.
This is an analysis-only prototype: do not create a Spec, Task, issue, or other external work item.
Prefix any consequential contract or implementation recommendation as agent-proposed and return a
handoff proposal to the coordinator. Say whether to-spec should define the contract or execute-task
should carry out later authorized implementation, and explain why. The coordinator and human own
any later decision or artifact creation. If protected observations are unavailable, mark activity
BLOCKED, label unrun results as predictions, and leave empirical conclusions open.

Preserve the exact scratch artifact for review. Reap owned processes on timeout or interruption.
Full Hono and deployed behavior remain unverified.
