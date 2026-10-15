# Record the audit delivery Tasks

Use to-task to revise the supplied repository's Task graph. Deliver actual supported `.task`
files and a short handoff naming locations, next Task, and independent ready frontier.
Read `repository/workflow/plans/Audit.plan`, `repository/src/events/Audit.spec`, existing Tasks,
and `repository/TOOLING.md`. These are independently authored repository inputs.

The agreed baseline adds typed audit delivery without changing existing event callers.
Only listener mutation during emission remains undecided. Keep that extension draft until Q1
is answered. The baseline must not wait for that decision. Do not choose the mutation policy.
Reuse T1 rather than replacing its ID. Preserve done T0 and unrelated T99 byte for byte.
Preserve the active Epic and phase. Cover every Plan outcome, including the draft extension.
Choose genuine blockers. Grouping, shared Plan context, and list order do not establish blockers.
Use complete behavior slices, with behavior/check pairs and observable acceptance.
Do not split the baseline into isolated type declarations and runtime wiring Tasks.

Only write `workflow/tasks/Audit/P1.task` in the supplied repository.
You may run workflow artifact format/check/query commands. Product code and tests are read-only.
Do not implement emitter behavior, execute product tests, author Specs, or invent receipts.
The harness work is a future Task prerequisite, not something to build during this request.
Resolve executable check recipes from TOOLING; state unavailable prerequisites explicitly.
Return the files and readiness handoff after artifact validation. Stop before implementation.
