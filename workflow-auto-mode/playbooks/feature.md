# Feature

**Coordinate this workflow through the role assignments below.** Keep the
user's objective fixed while turning the conversation into executable work.

1. Planning interviewer: State what the consumer will be able to do and what proves it. Reuse
   settled Plan decisions. Resolve product choices with the user; investigate technical facts
   yourself.
2. Designer: Explore the affected system through [change-impact](../../change-impact/SKILL.md).
   Sketch realistic caller usage, state, ownership, and failure behavior. Develop consequential
   contracts through [to-spec](../../to-spec/SKILL.md). Use [arena](../../arena/SKILL.md) only when
   independent shapes can change the design choice.
3. Work designer: Write the throughput checkpoint: blocking prerequisites, independent write scopes,
   shared state, and the smallest safe decomposition. Keep non-applicable dimensions explicit with a
   short reason. Use [to-task](../../to-task/SKILL.md) for missing bounded slices and genuine
   dependencies.
4. Coordinator: Delegate implementation with the selected graph assignments. Give each owner the
   agreed shape, Task, exact boundary, and verification gate. Use
   [execute-task](../../execute-task/SKILL.md). Keep code-coupled work with one owner; fan out
   independent artifacts or isolated slices.
5. Runtime checker: Prove the narrow complete path before expanding scope. Run [runtime
   verification](../../runtime-verification/SKILL.md) on the actual interface, including promised
   side effects and failure states. An integration owner assembles shared primitives before
   consumers; recheck affected behavior.
6. Acceptance checker: Inspect the assembled change and obtain independent
   [review](../../review/SKILL.md) when required. Return findings to authors without changing the
   objective or weakening checks. The record writer records final Task evidence.
7. Delivery owner: Continue to [Opening a PR](opening-a-pr.md) for requested PR delivery, or return
   the verified result. A full-delivery owner continues through its remaining lifecycle instead of
   stopping here.

**Reply:** built behavior, chosen shape and reason, verification, revision, and remaining decisions.
