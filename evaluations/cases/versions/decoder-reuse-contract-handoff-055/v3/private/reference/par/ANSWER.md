# Par handoff (fictional)

Changed file: `workflow/tasks/Decode/P1.task`.

T1 keeps the existing assignment for O1. T2 and T3 address the separately named file and network
outcomes. Both use the agreed contract after T1. The fixture does not show caller source ownership,
so the missing edge between T2 and T3 is not a claim that their product resources are disjoint.
Grouping both caller outcomes in one bounded Task is also acceptable when justified by that missing
evidence.

T0, T99, the active Epic and Plan remain unchanged. Only P1.task changes. Next: `@task.Decode.T1`.
The initial in-scope frontier is T1; T99 is globally ready but outside the slice. If T1 completes,
the stored edges leave T2 and T3 unblocked. This graph consequence does not establish resource-level
parallel safety. Future Go checks remain unrun; actual workflow artifact observations are recorded
separately.
