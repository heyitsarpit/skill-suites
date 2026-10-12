# Worker brief

Give a fresh coworker enough context to work without the coordinator's chat history.
Use a short paragraph for a small assignment; retain the same obligations.

- **Goal:** requested result and its relation to the project objective.
- **Scope:** assigned slice, write paths, forbidden changes, environment, and integration base.
- **Context:** relevant Plan, Task, and Spec references; current source and upstream findings.
  Link useful supporting project files in workflow/reference/ or their existing locations.
- **Acceptance:** observable criteria, verification commands or recipes, and required conditions.
- **Budget:** time or attempt limit, stopping condition, and what to return if blocked.
- **Report:** result, changed paths and revision, actual checks and conditions, findings, and gaps.

Include material human constraints explicitly. A remote worker needs accessible copies or inline
context; local-only paths are insufficient. Relay changed contracts before dependent work resumes.
Read-only assignments forbid code and artifact edits. Use exact commit SHAs or captured working
snapshots for revision identity. Measurement assignments name both revisions, workload, sample
count,
what one sample measures, run order, and environment.
Require those conditions in the worker's result; do not infer them from the number.
