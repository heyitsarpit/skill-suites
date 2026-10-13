# Hillclimb

**Coordinate this workflow through the role assignments below.**
Use for sustained improvement of a declared metric, not a single speculative optimization.

1. Experiment author: Ground the workload and reproduce the complained-of behavior. Fix the target,
   direction, regression gates, budget, and stopping predicate. If current valid evidence already
   proves the target, confirm it and finish without manufacturing more attempts.
2. Harness author/checker: Run [hillclimb](../../hillclimb/SKILL.md) to establish a sensitive,
   repeatable harness and baseline. Its method owns the frozen sampling rules and Task experiment
   ledger. Do not start a second ledger.
3. Experiment author: Select one hypothesis from measured costs. Use
   [optimize-software](../../optimize-software/SKILL.md) for missing candidate guidance; return its
   findings to this loop. Delegate the attempt with an isolated base, scope, and exact gate.
4. Measurement checker: Measure before/after and run regressions. Inspect output completeness and
   the actual diff. Accept only changes beyond the decision threshold that preserve the contract.
   The executor saves rejected/inconclusive evidence and patches, then restores only its attempt.
5. Record writer: Record every attempt, including failures. Advance the baseline only for accepted
   work. The executor commits accepted units only when authorized; otherwise it retains the tested
   state and saved patch.
6. Coordinator: On repeated rejection, assign an investigator to question the mechanism or premise
   before another compensation. Stop at the predicate, explicit boundary, budget, or evidenced dead
   end; report an unmet target.
7. Coordinator: Use [Autonomous run](autonomous-run.md) for needed wake/restart support while
   retaining this metric's stopping rule. Continue to requested [PR delivery](opening-a-pr.md) with
   the evidence.

**Reply:** target, scoped baseline/final, delta, kept/rejected/inconclusive counts, ledger,
remaining gap.
