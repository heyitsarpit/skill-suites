# Actual artifact observations

Scope: workflow artifact CLI v0.1.0 only. Exact argv, exit codes, and stdout are in
`evaluations/reviews/adapter-first-publish-task-boundary-056/versions/v2/artifact-checks.json`.

All 21 recorded commands exited 0 across public, par, and near-miss roots. Formatting and
repository validation passed. The public pre-solution P1 contains T0, the open T1 stub, and T99;
T1 is next, and T1 and unrelated T99 are globally ready. It contains no T2 output.

In par, T1 and T99 are globally ready; T2 is blocked only by T1. The in-scope adapter frontier is
T1. The near-miss adds T99 to T2's blockers, and the CLI reports both unresolved blockers.

Future build, test, publish, Trusted Publisher, release, and npm approval actions were not run.
No product result, publication, or observed maintainer activity is claimed.
