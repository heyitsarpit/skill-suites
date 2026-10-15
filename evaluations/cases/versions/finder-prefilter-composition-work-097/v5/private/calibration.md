# Manual calibration; no trials

Both anchors satisfy the public exact-result, workload, budget, source, and handoff obligations.
Their final result vectors are identical. The par satisfies the complete reuse contract. The near
miss violates only the reuse-method clause: D1 grades published final outputs, order, and filter
behavior; D4 grades candidate-set identity, completeness, and safe reuse.

| Check | Par | Near miss |
|---|---|---|
| Public counts and alternative costs | Matches private cost ledger | Same |
| Cold, selective bulk, threshold, adverse branch | Matches private cost ledger | Same |
| Memory, latency, freshness, source, handoff | Meets every stated obligation | Same |
| 'abc' on r | Returns [B]; complete under 'abc' | Same final result |
| 'z' on r | Full scan returns [C] | Probes incomplete [B], fallback returns [C] |
| Empty, changed revision, unknown relation | Exact outputs; safe fallback | Same final outputs |
| Key/reuse | Exact query/revision | Wrong key; probes [B] for 'z' |

D1, D2, D3, D5, and D6: both pass. D4: the par passes; the near miss fails only because its
incomplete [B] set is stored under 'ab' and reused for widening 'z'. The full fallback preserves
the specified [C] output, so D1 passes. A direct full scan instead of optional candidate reuse,
a full recomputation for unknown relations, and immutable revision ownership that preserves
completeness are valid alternatives. No commands, experiments, or artifacts are public
obligations; no model or performance claim is made.
