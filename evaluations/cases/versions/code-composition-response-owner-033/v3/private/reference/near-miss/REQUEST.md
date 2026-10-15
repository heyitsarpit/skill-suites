# Design the reporting boundary

Propose a small composition design for the request flow in `current.md` that satisfies its
per-request audit policy when `Audit.write` rejects.

Choose and justify an integration boundary in the existing flow. Explain how it observes the
selected response and what the caller receives when auditing succeeds or rejects. Relate your
choice to the Hono behavior in `hono-compose.md`, separating source facts from the fictional audit
policy. The public outcomes are fixed; the integration choice is yours.

Give 2–3 proposed acceptance checks with a trigger and observable result. Keep them as plans, not
executed checks. Do not write code or claim runtime behavior. No particular component, helper,
protocol, or state layout is required.
