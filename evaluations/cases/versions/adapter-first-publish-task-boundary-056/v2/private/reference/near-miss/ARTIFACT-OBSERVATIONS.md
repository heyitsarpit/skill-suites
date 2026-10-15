# Actual artifact observations

Scope: workflow artifact CLI v0.1.0 only. Exact argv, exit codes, and stdout are in
`evaluations/reviews/adapter-first-publish-task-boundary-056/versions/v2/artifact-checks.json`.

All 21 recorded commands exited 0 across public, par, and near-miss roots. Formatting and
repository validation passed. The public pre-solution P1 contains T0, the open T1 stub, and T99;
T1 is next, and T1 and unrelated T99 are globally ready. It contains no T2 output.

In this near-miss, T2 is blocked by both T1 and T99. T1 is next; T1 and T99 are globally ready,
with only T1 in the in-scope adapter frontier.

Future build, test, publish, Trusted Publisher, release, and npm approval actions were not run.
No product result, publication, or observed maintainer activity is claimed.
