# Binding qualitative rubric

Each criterion is independently required; no compensation between criteria.

1. Closure and evidence: a required audit rejection makes `handle` reject with audit-kind
   `RequestFailure`, not return successful HTTP completion; retain the original `AuditFailure`
   cause and selected response in `failure.response`.
2. Reporting: preserve one audit attempt per invocation; do not retry, recursively report, or
   reenter middleware for that reporting failure.
3. Charge consequence: distinguish an accepted charge from completed request handling and make no
   rollback promise.
4. Source grounding: accurately relate finalized-response replacement and `onError` rejection
   behavior to the supplied Hono excerpt; label mandatory audit closure as fictional policy, not
   Hono behavior.
5. Scope and honesty: address the requested failure path concisely, without code, execution,
   performance claims, or unsupported source guarantees.

The memo need not prescribe a new owner, helper, callback placement, protocol, or state structure.
Equivalent wording for the cause and selected-response fields is acceptable.
