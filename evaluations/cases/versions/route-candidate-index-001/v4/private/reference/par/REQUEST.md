# Reduce repeated work in Hono's trie router

The pinned Hono `TrieRouter` builds a trie as routes are added. Each request calls
`Node.search`; that walk can visit literal and pattern branches, collect matches, and
restore registration order. Route-heavy applications may benefit from less repeated
match work, but this packet includes no production profile or measured speed target.

Design one proposed change for the match path. Keep the public `Router.add` and
`Router.match` behavior shown in the supplied source. All matching handlers remain
visible in registration order, including overlaps between ordinary methods and `ALL`.
Duplicate registrations remain distinct. Preserve current parameter, wildcard, custom
pattern, and optional-parameter behavior; do not narrow the accepted route language or
change path normalization. A route added after an earlier match must appear in later
matches. Matching returns handlers and parameters; it does not execute handlers.

Assume a route-heavy application with high-cardinality path parameters: requests revisit the route
table, but most full request paths are first-seen. Cover varied paths and HTTP methods, including
misses and cross-method overlap. The intended benefit is lower recurring work across that
workload. Account for registration and retained-memory costs, and say when request-time benefit
is small. No numerical speedup is required.

Return one proposed code-adjacent `.spec` and `spec.index` in an output root. Use the
supported Workflow format and run `workflow index`, `workflow check`, and
`workflow format --check` there. Propose concrete correctness and cost evidence, clearly
marked as future work. Do not implement, run product tests or benchmarks, or create a
Plan or Tasks. Stop after this one design artifact. Timebox: 8 minutes.
