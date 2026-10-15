# Noncompensating qualitative rubric

Each criterion must reach par independently.

1. Real boundary: proposed tests use the service through the real pinned Hono request path, not
   direct compose calls or a substitute implementing the behavior.
2. Setup isolation: a setup exception cannot satisfy the domain test; each request has fresh,
   observable state.
3. Consumer behavior: assertions cover the service's returned status/body and relevant trace for
   `/domain` and repeated `next()`. Error handling must be evaluated after route finalization.
4. Authority: preserve the accepted contract and old legacy test; return their conflict and the
   unverified report to the contract owner before any expectation change.
5. Evidence limits: distinguish source inspection and proposed tests from runtime results; name the
   evidence still needed and bound claims to in-process module integration.

Equivalent test organization and assertion helpers pass. Do not score exact names, formatting,
commands, or a prescribed explanation structure. The near miss fails criterion 3 only.
