# Close the audit-failure boundary

Write a concise design memo for the reporting-failure path in `current.md`. State what a caller can
observe when the required audit attempt rejects after a response has been selected. Relate the
relevant finalized-response and error-handler behavior in `hono-compose.md` to this path, separating
Hono source behavior from the fictional reporting policy.

Keep the memo to this failure path. No implementation, code, execution, or runtime claims are
requested.
