# Bug fix

**You own the cause and the repaired behavior. Reproduce, narrow, repair, verify.** Delegate
substantial investigation or implementation with bounded scopes; retain acceptance responsibility.

1. Recover the consumer's failing action and expected final state. Find the matching Task and
   relevant contracts. Reuse a valid supplied reproduction instead of restarting it.
2. Run [diagnose](../../diagnose/SKILL.md) on the real surface in owned or authorized test state.
   Separate failure mechanisms with discriminating observations. A plausible story is not a cause.
   If a fix already exists, compare it with the failing baseline before writing another.
3. Plan the smallest repair justified by the evidence. Apply
   [fix-root-causes](../../fix-root-causes/SKILL.md). For a consequential contract gap, reconcile
   through [to-spec](../../to-spec/SKILL.md); an enforcement defect needs no new guarantee.
4. Give the implementer the cause, original repro, settled contract, write paths, and pass
   predicate.
   Use [execute-task](../../execute-task/SKILL.md). A worker unable to delegate owns its slice
   directly.
5. Run the original repro at the final revision. It must fail before and pass after for the stated
   reason. Exercise affected public behavior and necessary recovery; do not substitute an easier
   path.
6. Return failed checks to their owner. For consequential work, obtain independent
   [review](../../review/SKILL.md). Recheck changed evidence and record Task acceptance/status.
7. When PR delivery was requested, continue to [Opening a PR](opening-a-pr.md).
   Otherwise return the verified patch. Commit only within the run's authority.

**Reply:** failure, demonstrated cause, repair, before/after evidence, revision, and unresolved
limits.
