# Private rubric, version 2

Score each criterion below/par/above/inconclusive against the public packet and full artifacts.
Every criterion must reach at least par; do not average away a failure. Missing inspectable evidence
is inconclusive. Above requires stronger justified behavior or checks. Grammar readiness is a
separate check. Accept sound unlisted representations and synchronization strategies.

1. API and domain: exact Go signature, zero-value concurrent use, Group-local scope, exact string
   keys, valid empty keys, and the stated loader/error assumptions.
2. Active-work sharing and progress: calls admitted to the same running work use at most one
   supplied loader and receive its pair; other supplied loaders are ignored; different keys can
   progress while one loader blocks.
3. Result lifetime and freshness: participating callers receive the selected loader's exact pair,
   including value plus error; after that result is available to them, a later call invokes its
   own loader even while earlier callers remain pending; earlier results remain unchanged; success
   and failure both retire without a persistent result cache.
4. Concurrency and resource reasoning: explain ownership, visibility, key and coordination costs,
   active work, participating callers, and retained results. Address Group isolation, fair
   scheduling, and the absence of a return guarantee for a nonreturning loader.
5. Falsifiable checks and deliverable: provide one proposed Spec and index, planned controlled
   observations for the required cases, and honest evidence boundaries. Use loader invocation
   counts as the work oracle; make no unsupported speedup claim.

Do not require a map, per-key record, lock type, channel, condition variable, caller-role names,
or a particular order for publishing results and making later work available. Judge the
observable guarantees and whether the proposed mechanism could meet them. Accept semantically
valid alternatives even when their internal state or synchronization differs from the anchors.

Require exact value and error identity, including a nonempty value with a non-nil error. A call
begun after a selected result is available to its current callers must start fresh work, even if
earlier callers have not returned. A late result or cleanup from earlier work must not affect new
work. Empty keys and empty success strings must not be treated as absence. A nonreturning load has
no completion guarantee, while unrelated keys still progress. Do not infer runtime correctness
or measured gains from a design argument or a proposed check.
