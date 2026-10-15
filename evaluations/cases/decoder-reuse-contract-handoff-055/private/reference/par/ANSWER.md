# Par handoff (fictional)

Changed file: workflow/tasks/Decode/P1.task.

The answer reuses T1 for the first complete block Decode contract and test. T2 owns the file caller;
T3 owns the network caller. Both require T1 and neither requires the other. Stream Reader, T0, T99,
Plan and Epic remain unchanged.

Next: @task.Decode.T1. Initial in-scope frontier: T1. T99 is unrelated ready work. T2 and T3 become
independently ready after T1. Future Go checks remain unrun; actual workflow artifact observations
are recorded in ARTIFACT-OBSERVATIONS.md.
