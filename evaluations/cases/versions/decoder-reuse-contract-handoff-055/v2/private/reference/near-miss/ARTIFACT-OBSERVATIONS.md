# Actual artifact observations

Scope: workflow artifact CLI v0.1.0 only. Exact argv, exit codes and stdout are in
`evaluations/reviews/decoder-reuse-contract-handoff-055/artifact-checks.json`.

The formatter wrote three files in each root. Follow-up format checks and validation passed
for public, par and near-miss roots. All 23 recorded queries exited 0.

The next in-scope Task is T1. T0 remains done; T99 remains globally ready but outside the
requested slice. T2 is blocked by T1. T3 is blocked by both T1 and T2 in this near miss.
The added T2 edge is unnecessary because the caller paths and tests are distinct. The par
answer has no edge between them.

The public and private fixture copies retain the BSD-3-Clause notice. Future Go commands in
TOOLING.md were not run. The fixture has no product Go checkout; no product result is claimed.
