# Manual static calibration

Complete examples: `reference/par/ANSWER.md` and `reference/near-miss/ANSWER.md`.
Each REQUEST is byte-identical to the public request. No source tests, candidates or benchmarks ran.

- Source and adaptation: both examples separate Hono facts from the model.
- Work reduction: both choose request-local decoded text and price another feasible approach.
- Equivalence and lifecycle: par uses opaque identity; near miss aliases by URL.
- Costs and tradeoff: both account for owner charges and transient peak memory.
- Verification and limits: both tie checks to fixtures and label predictions.

The near miss changes only the equivalence key. Fixture D has concurrent requests with the same URL
and length but different bodies; a shared URL entry cannot satisfy both. Other analysis is
synchronized with the par example. This is static calibration, not runtime proof.

Other sound strategies may pass. Reject cross-identity reuse, serialization as lexical text,
unpublished pending work, parse errors poisoning text, unpriced copies, wrong error categories, or
cleanup that cancels another request. Cost efficiency cannot excuse contract violations.
