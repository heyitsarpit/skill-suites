# Par handoff (fictional)

Changed file: `workflow/tasks/Preview/P1.task`.

The output reuses T1 for a complete controlled-clock get path and explicitly checks that a
no-callback instance follows Date.now. T2 covers has at the boundary on a separate instance; T3
uses public get boundaries to prove replacement survives the old deadline and expires at the
renewed deadline. Both depend on T1, and neither depends on the other. The Plan, Epic, T0 and T99
stay unchanged.

Next: `@task.Preview.T1`. Initial in-scope frontier: T1. T99 is unrelated ready work. T2 and T3
become independently ready after T1. Product commands and observations are future work; only
workflow artifact observations are recorded in ARTIFACT-OBSERVATIONS.md.
