# Actual static artifact observations: near miss

Recorded 2026-10-15T10:04:56Z with workflow v0.1.0. Product commands and workloads were not run.
Each command ran from this anchor's `repository` directory.

- `workflow format --write` — exit 0; stdout: `Formatted 1 file.`
- `workflow format --check` — exit 0; stdout: `Selected workflow artifacts are formatted.`
- `workflow check` — exit 0; stdout: `Repository is valid.`
- `workflow show @epic.Preview --tree` — exit 0; 4 Tasks: T0 done, T1, T2 and T99 open.
  T2 is blocked by T1. T1 satisfies O1; T2 satisfies O2 and O3.
- `workflow list task --ready --epic Preview` — exit 0; T1 and unrelated T99 are ready.
- `workflow next --epic Preview` — exit 0; next is `@task.Preview.T1`.
- `workflow show @task.Preview.T1 --why` — exit 0; T1 is ready.
- `workflow show @task.Preview.T2 --why` — exit 0; T2 is not ready because open T1 is its
  blocker. The CLI reports `Reasons: unresolved-blocker` and `Unresolved blockers: @T1`.

The initial in-scope frontier is T1. T99 is globally ready but unrelated; after T1, T2 is
actionable. These are artifact observations only, not cache behavior evidence. Product checks
remain future work, and product source/test paths remain deferred until checkout or design.
