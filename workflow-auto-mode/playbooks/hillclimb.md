# Hillclimb

Freeze a sensitive baseline, test one hypothesis at a time, and retain only checked improvements.
Stop at the declared target or run limit.

1. `agent:experiment-author`: Ground the workload and reproduce the complained-of behavior. Fix the
   target, direction, regression gates, budget, and stopping predicate. If current valid evidence
   already proves the target, confirm it and finish without manufacturing more attempts.
2. `agent:experiment-author`: Build the harness using
   [the experiment method](../../hillclimb/references/experiment.md). Read shared contracts and
   author sections only.
   `agent:measurement-checker` validates sensitivity, sampling, and the baseline. The experiment
   method defines sampling rules; `agent:record-writer` maintains its Task ledger.
   Do not start a second ledger.
3. `agent:experiment-author`: Select one hypothesis from measured costs. Use
   [optimize-software](../../optimize-software/SKILL.md) for missing candidate guidance; return its
   findings to this loop. `agent:workflow-coordinator` assigns `agent:implementer` one attempt with
   an isolated base, scope, and exact gate.
4. `agent:measurement-checker`: Measure before/after and run regressions. Inspect output
   completeness and the actual diff. Accept only changes beyond the decision threshold that preserve
   the contract. The `agent:implementer` saves rejected/inconclusive evidence and patches, then
   restores only its attempt.
5. `agent:record-writer`: Use [the Task
   ledger](../../hillclimb/references/experiment.md#task-experiment-ledger-record-writer).
   Record every attempt, including failures. Advance the baseline only for
   accepted work. The `agent:implementer` commits accepted units only when authorized; otherwise it
   retains the tested state and saved patch.
6. `agent:workflow-coordinator`: On repeated rejection, assign `agent:source-investigator` to
   question the mechanism or premise before another compensation. Stop at the predicate, explicit
   boundary, budget, or evidenced dead end; report an unmet target.
7. `agent:workflow-coordinator`: Use [Autonomous run](autonomous-run.md) for needed wake/restart
   support while retaining this metric's stopping rule. Continue to requested [PR
   delivery](opening-a-pr.md) with the evidence.

**Reply:** target, scoped baseline/final, delta, kept/rejected/inconclusive counts, ledger,
remaining gap.
