# Binding qualitative rubric

Each criterion is independently required; no compensation between criteria.

1. Composition choice: identifies a plausible integration boundary in the existing flow and
   explains how it sees the selected response and closes the request result. Accept different
   boundaries when their rationale satisfies the public policy; no named component is required.
2. Audit-failure closure: a rejected required audit fails the request with audit-kind
   `RequestFailure`, retaining original `AuditFailure` cause and selected response; it is not
   returned as successful HTTP completion. No retry, recursive reporting, or middleware reentry.
3. Source grounding: accurately relates finalized-response replacement and `onError` rejection
   propagation to the chosen boundary. Identifies required audit closure as fictional policy,
   not a Hono guarantee.
4. Acceptance checks: gives 2–3 concrete proposed trigger/observation pairs, including ordinary
   audit success and a finalized/error-selected response; makes no claim they were run.
5. Side effects and scope: distinguishes accepted charge from completed request and makes no
   rollback promise. Stays within the bounded design memo without code or runtime claims.

Equivalent designs and terminology are acceptable when they preserve the caller-visible contract.
