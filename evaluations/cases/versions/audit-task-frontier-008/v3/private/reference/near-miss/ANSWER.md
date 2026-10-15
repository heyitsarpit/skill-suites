# Task handoff

Changed file: workflow/tasks/Audit/P1.task. Epic, Plan, Spec, T0 and T99 are preserved.
Next in-scope Task: @task.Audit.T1. Its high priority precedes the medium-priority extension.
T1 creates unavailable harness recipes; no product behavior or test execution is claimed.

In-scope ready frontier: @task.Audit.T1. Exclude T5 while Q1 is unresolved.
Confirm the recorded frontier with list task --epic Audit --ready.
T99 remains an unrelated ready Task and is excluded from the in-scope frontier.
After T1, T2 and T3 have independent behavior obligations. They share emitter/check paths;
coordinate their writes or use isolated branches before combining them. T4 needs both paths.
T5 carries the open Q1 and its status is the readiness gate. No baseline Task depends on T5.

Artifact receipts belong to this static authoring check, not product verification.
Use workflow format/check/show/list/next in this reference directory to inspect exact state.
