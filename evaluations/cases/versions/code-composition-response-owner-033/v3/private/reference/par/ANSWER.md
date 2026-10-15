# Reporting boundary design

I would put one reporting step at the request-completion seam reached after `compose` has selected
its response and before `handle` delivers its result. This point can record the selected outcome
without changing the existing response-selection rules. It also keeps reporting rejection out of
middleware catch paths that can invoke error handling again.

On audit success, the completion step returns the selected response. If `Audit.write` rejects, it
rejects `handle` with `RequestFailure` of kind `audit`, retaining the original `AuditFailure` cause
and selected response in `failure.response`. There is one attempt, no retry or recursive reporting,
and no middleware reentry. The charge may already be accepted; no rollback is promised.

The Hono excerpt allows an error-handler response to replace finalized response state when the
Error path is active. Its awaited `onError` can reject into an outer handler catch if nested under
one; Hono promises no global exactly-once routing. That source behavior informs the boundary choice
but does not define the fictional required-audit policy.

Proposed acceptance checks, not run:

1. V1 route returns 201 and audit succeeds: `handle` returns 201 after one audit attempt.
2. V3 finalizes 202, then `BillingFailure` selects 502; successful audit leaves 502 selected.
3. V6 audit rejects after the V1 201: `handle` rejects with audit kind, original cause and 201 in
   `failure.response`; there is one attempt and no middleware reentry.
