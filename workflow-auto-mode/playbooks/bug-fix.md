# Bug fix

1. `agent:source-investigator`: Recover the consumer's failing action and expected final state. Find
   the matching Task and relevant contracts. Reuse a valid supplied reproduction instead of
   restarting it.
2. `agent:diagnostician`: Run [diagnose](../../diagnose/SKILL.md) on the real surface in owned or
   authorized test state. Separate failure mechanisms with discriminating observations. A plausible
   story is not a cause. If a fix already exists, compare it with the failing baseline before
   writing another.
3. `agent:implementer`: Plan the smallest repair justified by the evidence. Apply
   [fix-root-causes](../../fix-root-causes/SKILL.md). For a consequential contract gap, hand
   findings to `agent:spec-author` through [to-spec](../../to-spec/SKILL.md); an enforcement defect
   needs no new guarantee.
4. `agent:workflow-coordinator`: Give the `agent:implementer` the cause, original repro, settled
   contract, write paths, and pass predicate. Use [execute-task](../../execute-task/SKILL.md). A
   specialist returns additional assignment needs to the `agent:workflow-coordinator`.
5. `agent:runtime-operator`: Run the original repro at the final revision. It must fail before and
   pass after for the stated reason. Exercise affected public behavior and necessary recovery; do
   not substitute an easier path.
6. `agent:acceptance-checker`: Return failed checks to their owner. For consequential work, obtain
   independent [review](../../review/SKILL.md). Recheck changed evidence. The `agent:record-writer`
   updates Task acceptance/status.
7. `agent:delivery-operator`: When PR delivery was requested, continue to [Opening a
   PR](opening-a-pr.md). Otherwise return the verified patch. Commit only within the run's
   authority.

**Reply:** failure, demonstrated cause, repair, before/after evidence, revision, and unresolved
limits.
