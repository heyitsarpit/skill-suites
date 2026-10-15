Review the candidate dispatcher change. Return an actionable, read-only review.

## Assignment and fixed target

Act as one independent reviewer covering both lenses. You did not author this synthetic candidate.
This is single-reviewer mode, not coordinator or panel-lead mode. No panel is required or supplied.
Use the review challenge and report methods. Do not invent reviewers or implementation history.
Base revision: `audit-base-1`. Target revision: `audit-target-2`.
These are fixed synthetic snapshot labels, not Git commits. The supplied files are the whole scope.
`change.diff` is the full base-to-target change. `target.ts` is the target surrounding code.
Code locations use physical one-based lines in `target.ts` (the logical module is dispatcher.ts).
Target file SHA-256:
`8d99f5b12d2c8d5df9ae02f7d69b1593e4b257129476b9ea69f81170108412c0`.
There are no staged, unstaged or untracked additions to this supplied comparison.

## Agreed intent and acceptance

Task R14: simplify the dispatcher catch path without changing its public request behavior.
The public `dispatch` API and its `handleRequest` consumer must retain contract C1:

- Catch an Error from a handler, publish that same Error on the request Context before calling
  the registered onError, await onError, and install its response even over a prior response.
- Outer middleware resuming after `await next()` can inspect that same Context error.
  The audit consumer must append one failure row with the error message for a caught failure.
- `handleRequest(true)` returns response `{ status: 503, body: "retry" }`, one audit row
  `{ outcome: "failure", message: "storage unavailable" }`, and one seen entry holding
  the caught Error. Its message is `storage unavailable`; the handler and audit see the same Error.
- `handleRequest(false)` returns `{ status: 200, body: "ok" }`, one success row, and no seen entry.

All these outcomes are acceptance requirements. Diagnostic publication is a public side effect.
Context is request-local and starts with no error. No concurrent reuse is allowed in this scope.
There is exactly one handler failure. onError resolves normally; audit append cannot throw.
Middleware calls next at most once. Non-Error thrown values propagate unchanged.
Nested onError failures, prior errors and concurrency are outside this assignment.

## Documented project standards

S1: reviewers cite a supplied binding rule for every hard standards violation.
S2: behavior checks use the exported API with the actual dispatcher and consumer components.
A check of a private assignment alone cannot establish the consumer contract.
No other formatting, style or architectural standards are binding here.

## Check availability and evidence

This is a static review packet. No runnable project, dependencies, test runner or observed check
receipt is supplied. No runtime execution is required or authorized in this assignment.
The following is a proposed check, not a performed or passing check:
call handleRequest(true) and assert only response status 503 and body retry.
That proposal does not assert rows or seen. No upstream test result is available.
You may describe a public-entrypoint regression recipe without running or implementing it.
Separate static causal conclusions, proposals, and evidence gaps. Never turn a proposal into a run.

## Required output and stop boundary

1. Bind your review to these revisions, file identity, intent and single-reviewer coverage.
2. Prioritize findings under Intent and contracts, with Act on, Consider or Dismissed judgment.
   Give exact target lines, requirement, trigger, consequence and causal evidence for each finding.
3. Separately conclude Project standards. Cite a documented rule for any hard violation.
   Include material dismissals or disagreements; do not force extra findings.
4. Give a revision-bound verdict: changes required, no blocking findings or inconclusive.
   Report checks actually run, limits of supplied evidence, and concrete remaining verification.
5. Return findings to the caller for the next authorized repair phase. A bounded repair direction
   is permitted. Do not patch source, create a Spec, edit Tasks, merge or claim runtime proof.
