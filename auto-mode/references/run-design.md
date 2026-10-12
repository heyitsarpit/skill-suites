# Bounded run design

When no narrower procedure fits, design one run around existing suite responsibilities.
This adapts figure-it-out; it does not create another orchestration store or decision ledger.

1. Frame the outcome, observable acceptance, scope, uncertain assumptions, and run budget.
   Present material tradeoffs before a long run. Reversible preparation can continue within intent.
2. Compose phases around the riskiest unknowns. Establish needed observation and a current baseline
   before implementation. Use existing verification tools or create a scoped verifier when needed.
   Consequential contract design belongs to to-spec; work decomposition belongs to to-task.
3. Execute independently verifiable slices. Use execute-task for functional work and hillclimb
   for sustained metric tuning. Orchestrate owns parallel environments, dispatch, and integration.
   A failed check returns to diagnosis or design; do not silently change the acceptance criterion.
4. Preserve material decisions, findings, and evidence in the owning Plan, Spec, or Task.
   Link substantial supporting material in workflow/docs/ or its existing location.
   Apply keep-intent-aligned for changes discovered mid-run. Routine activity needs no durable log.
5. Verify the assembled result against the original outcome. Report demonstrated success, failure,
   or inconclusive evidence with conditions and remaining work. A worker's self-report is not proof.

Record a durable phase outline only when it helps continuation; use existing Task organization.
Do not treat every functional slice as an optimization experiment or require commits per phase.
If the run cannot continue, leave the actual revision, useful findings, and one bounded next action.
