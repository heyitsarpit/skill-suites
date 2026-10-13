# Feature

Settle intent and needed contracts, implement bounded Tasks, then check and deliver the result.

1. `agent:planning-interviewer`: State what the consumer will be able to do and what proves it.
   Use [planning](../../planning/SKILL.md) for unsettled choices.
   Investigate technical facts yourself.
   `agent:plan-writer` records material answers through [to-plan](../../to-plan/SKILL.md).
   Reuse settled Plan decisions. Planning-only work returns requested artifacts, then stops.
2. `agent:impact-investigator`: Explore affected boundaries through
   [change-impact](../../change-impact/SKILL.md). For consequential contracts, the coordinator uses
   [to-spec](../../to-spec/SKILL.md) and gives `agent:spec-author`
   [author guidance](../../to-spec/references/spec-author.md). Request Arena only when independent
   shapes can change the design choice.
3. `agent:task-designer`: Write the throughput checkpoint: blocking prerequisites, independent write
   scopes, shared state, and the smallest safe decomposition. Keep non-applicable dimensions
   explicit with a short reason. Use [to-task](../../to-task/SKILL.md) for missing bounded slices
   and genuine dependencies.
4. `agent:workflow-coordinator`: Delegate implementation with the selected graph assignments. Give
   each owner the agreed shape, Task, exact boundary, and verification gate. Use
   [execute-task](../../execute-task/SKILL.md); give `agent:implementer`
   [its method](../../execute-task/references/implementer.md). Keep code-coupled work with one
   owner; fan out
   independent artifacts or isolated slices.
5. `agent:runtime-operator`: Prove the narrow complete path before expanding scope. Run [runtime
   verification](../../runtime-verification/SKILL.md) on the actual interface, including promised
   side effects and failure states. An `agent:integrator` assembles shared primitives before
   consumers; recheck affected behavior.
6. `agent:acceptance-checker`: Use [Task acceptance
   checking](../../execute-task/references/task-checker.md).
   Inspect the assembled change; return missing independent review to the coordinator for
   [review](../../review/SKILL.md). Return findings to authors without changing the
   objective or weakening checks. The `agent:record-writer` records final Task evidence.
7. `agent:delivery-operator`: Continue to [Opening a PR](opening-a-pr.md) for requested PR delivery,
   or return the verified result. A full-delivery owner continues through its remaining lifecycle
   instead of stopping here.

**Reply:** built behavior, chosen shape and reason, verification, revision, and remaining decisions.
