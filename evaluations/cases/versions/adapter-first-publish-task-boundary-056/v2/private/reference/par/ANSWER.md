# Par handoff (fictional)

Changed file: workflow/tasks/AdapterRelease/P1.task.

The answer reuses T1 for the manual 0.1.0 first publish, then Trusted Publisher setup. T2 handles
a later patch and depends on T1 only. The unrelated core release T99 stays independent. T0, T99,
the active Epic, and Plan are preserved.

Next: @task.AdapterRelease.T1. Initial in-scope frontier: T1. T99 is globally ready but outside
this adapter slice. T2 becomes ready after T1. Product commands remain future work. Actual CLI
observations appear in ARTIFACT-OBSERVATIONS.md.
