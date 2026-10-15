# Actual artifact observations

Scope: workflow CLI v0.1.0. Exact argv, exit codes, stdout, and stderr are in
`skills/evaluations/reviews/decoder-reuse-contract-handoff-055/versions/v3/artifact-checks.json`.

The formatter wrote one file in the public root. The par and near-miss Task files already matched
canonical formatting. Format checks and `workflow check` passed for all three roots. All 28
recorded CLI commands exited 0.

In each answer root, T1 is the next in-scope Task. T0 remains done. T99 is globally ready but
outside the requested slice. T2 and T3 are blocked by T1. Neither caller has a caller-to-caller
edge. The graph does not establish that their product files or resources are disjoint.

The par and near-miss fixtures retain the BSD-3-Clause notice. Future Go commands in TOOLING.md
were not run. The fixture has no product Go checkout; no product result is claimed. CLI validation
does not detect the near miss's framed-stream routing error.
