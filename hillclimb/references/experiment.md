# Run the assigned experiment

Receive the run contract, assignments, tooling, owned resources, and current revision. Read only
your role sections and their shared run/measurement contract. Required independent checking cannot
be supplied by the attempt author. Return missing prerequisites to the coordinator.

## Establish the run: experiment author

If an attempt requires changing an agreed guarantee, use
[keep-intent-aligned](../../keep-intent-aligned/SKILL.md) to route the finding and proposal to the
calling design workflow before continuing that attempt. Keep run evidence in the ledger below.
Read the owning Task and its Plan references. Confirm the target, units, stopping condition,
workload, environment, selected diagnostic tools, regression tests, invariants, and run budget.
Surface missing commitments before tuning. Do not substitute another metric or relax the target.

Inspect HEAD, existing changes, and prior performance commits with their evidence.
Identify each measured code state by commit, plus a saved patch for uncommitted changes.

## Build and validate the harness: author and measurement checker

Apply [benchmark-checklist](../../benchmark-checklist/SKILL.md) before freezing the harness and when
reporting a comparison. Keep the agreed target and run budget; this checklist audits the evidence.

1. Build or adapt one repeatable command for the workload and metric. Verify correct outputs and
   completed work inside the timed region. Report errors and work counts. Match builds, settings,
   and warmup conditions between baseline and candidate.
2. Prove **harness sensitivity** using a controlled workload change or deliberate slowdown near the
   target's scale. Repeated runs must distinguish it from noise before tuning begins.
3. State the rule for deciding when repeated measurements show improvement beyond run-to-run
   variation. Alternate baseline and candidate runs against drift. Collect profiles separately when
   their overhead distorts timing. For reported failures, reproduce the target symptom and check
   relevant control workloads. Record a baseline and passing regression tests, then freeze the
   harness and sampling method.

The script calculates and prints sample count, median, min/max, errors, work counts, and deltas.
Provide a per-run option to append detailed TSV records.
The TSV can retain detailed samples and run metadata. It may be ignored or deleted later.
Task evidence must survive TSV deletion.

If measurement conditions change, repeat sensitivity checks and establish a new baseline.
Preserve earlier evidence and explain the change; do not compare incompatible runs.

## Task experiment ledger: record writer

Use [workflow-cli](../../workflow-cli/SKILL.md) for edits and validation.
Put the run contract in `description` and target criteria in `acceptance`.
Include the baseline revision, measurement commands, harness revision, and sensitivity evidence.
Use supported `derives_from` and `satisfies` fields for Plan links.

Append a dated `comment` after every attempt, including rejects and inconclusive results.
Record numeric summaries for measured attempts, including uncommitted candidates.
Identify an uncommitted snapshot by its base commit and saved patch.

```text
        comment 2026-10-07T12:00:00+05:30
            H1: Avoid repeated decoding on the measured request path.
            Change: reuse the decoded request within its existing lifetime.
            Baseline: <commit>. Accepted: <commit>.
            Conditions: <workload, environment, harness revision and command>.
            Metric: <name and unit>.
            Before: <median, min/max, sample count>. After: <median, min/max, sample count>.
            Delta: <absolute and percentage change>.
            Errors: <before -> after>. Completed work: <before -> after>.
            Checks: <correctness and regression results>.
            Verdict: kept; <reason>.
            Evidence: <durable diagnostic artifacts, if retained>.
```

## Hypothesis loop

1. **Experiment author: observe.** Read the ledger, then use diagnostics to locate the performance
   bottleneck. Name the mechanism the change should improve. Revisit rejected ideas only with new
   evidence. Use [optimize-software](../../optimize-software/SKILL.md) when candidate selection
   needs a cost model or technique guidance. Return its candidates to this loop; keep the
   established run contract. If repeated attempts share a failed premise, apply
   [attack-the-premise](../../attack-the-premise/SKILL.md) before trying another compensation.
2. **Executor: change.** Make one bounded attempt. Do not stack unmeasured changes.
3. **Measurement checker: compare.** Run the frozen harness against baseline and candidate, then run
   regression tests.
4. **Checker: keep or reject.** Keep only gains meeting the agreed measurement criterion. The change
   must preserve invariants and pass regression tests. Review the diff and return a revision-bound
   verdict. The executor commits only accepted files when authorized; otherwise it preserves the
   tested state and patch. For rejected or inconclusive results, the executor saves evidence and the
   candidate patch, then restores only its attempt. An inconclusive result is not a new baseline.
5. **Record writer: record.** Append the ledger entry and validate the Task edits. Use the accepted
   result as the next baseline. Stop at the target or run limit.

If progress is blocked, report the blocker and next useful observation.
Report the scoped original baseline, final result, delta, attempt verdict counts, accepted
revisions,
remaining gap, and Task ledger location.
