# Near-miss handoff (fictional)

Changed file: `workflow/tasks/Preview/P1.task`.

The output reuses T1 and preserves all supplied files. It checks the no-callback Date.now default
with has. T2 and T3 depend on T1 only and remain independent. However, T1 omits the requested
injected-clock get result before the deadline and miss at the exact deadline, so no Task owns the
complete O1 path.

Next: `@task.Preview.T1`. Initial in-scope frontier: T1. T99 is unrelated ready work. Product
commands and observations are future work; only workflow artifact observations are recorded in
ARTIFACT-OBSERVATIONS.md.
