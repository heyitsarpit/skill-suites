# Actual artifact observations

Scope: workflow artifact CLI v0.1.0 only. Exact argv, exit codes and stdout are in
`evaluations/reviews/decoder-reuse-contract-handoff-055/artifact-checks.json`.

The formatter wrote three files in each root. Follow-up format checks and validation passed
for public, par and near-miss roots. All 23 recorded queries exited 0.

In the public and both answer roots, the active in-scope next Task is T1. T0 remains done;
T99 remains globally ready but outside the requested slice. Before T1 is complete, CLI
readiness shows T2 and T3 blocked by T1. Par output shows no edge between the caller Tasks.
The near-miss adds `@T2` to T3's blockers, so the CLI reports T3 blocked by T1 and T2.

The public and private fixture copies retain the BSD-3-Clause notice. Future Go commands in
TOOLING.md were not run. The fixture has no product Go checkout; no product result is claimed.
