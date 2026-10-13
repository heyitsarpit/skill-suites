---
name: hillclimb
description: >-
  Build and validate a benchmark harness, then iteratively improve performance toward an agreed
  target using selected diagnostic tools. Use for sustained tuning, rather than a one-off fix.
disable-model-invocation: true
metadata:
  kind: procedure
---

# Hillclimb

## Establish the run

If an attempt requires changing an agreed guarantee, use
[keep-intent-aligned](../keep-intent-aligned/SKILL.md) to route the finding and proposal to the
calling design workflow before continuing that attempt. Keep run evidence in the ledger below.
Read the owning Task and its Plan references. Confirm the target, units, stopping condition,
workload, environment, selected diagnostic tools, regression tests, invariants, and run budget.
Surface missing commitments before tuning. Do not substitute another metric or relax the target.

Inspect HEAD, existing changes, and prior performance commits with their evidence.
Identify each measured code state by commit, plus a saved patch for uncommitted changes.

## Build and validate the benchmark harness

Apply [benchmark-checklist](../benchmark-checklist/SKILL.md) before freezing the harness and when
reporting a comparison. Keep the agreed target and run budget; this checklist audits the evidence.

1. Build or adapt one repeatable command for the workload and metric.
   Verify correct outputs and completed work inside the timed region. Report errors and work counts.
   Match builds, settings, and warmup conditions between baseline and candidate.
2. Prove **harness sensitivity** using a controlled workload change or deliberate slowdown
   near the target's scale. Repeated runs must distinguish it from noise before tuning begins.
3. State the rule for deciding when repeated measurements show improvement beyond run-to-run
   variation.
   Alternate baseline and candidate runs against drift.
   Collect profiles separately when their overhead distorts timing.
   For reported failures, reproduce the target symptom and check relevant control workloads.
   Record a baseline and passing regression tests, then freeze the harness and sampling method.

The script calculates and prints sample count, median, min/max, errors, work counts, and deltas.
Provide a per-run option to append detailed TSV records.
The TSV can retain detailed samples and run metadata. It may be ignored or deleted later.
Task evidence must survive TSV deletion.

If measurement conditions change, repeat sensitivity checks and establish a new baseline.
Preserve earlier evidence and explain the change; do not compare incompatible runs.

## Task experiment ledger

Use [workflow-cli](../workflow-cli/SKILL.md) for edits and validation.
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

1. **Observe.** Read the ledger, then use diagnostics to locate the performance bottleneck.
   Name the mechanism the change should improve. Revisit rejected ideas only with new evidence.
   Use [optimize-software](../optimize-software/SKILL.md) when candidate selection needs a cost
   model
   or technique guidance. Return its candidates to this loop; keep the established run contract.
   If repeated attempts share a failed premise, apply
   [attack-the-premise](../attack-the-premise/SKILL.md) before trying another compensation.
2. **Change.** Make one bounded attempt. Do not stack unmeasured changes.
3. **Compare.** Run the frozen harness against baseline and candidate, then run regression tests.
4. **Keep or reject.** Keep only gains meeting the agreed measurement criterion.
   The change must preserve invariants and pass regression tests.
   Review the diff. For an accepted result, commit only accepted files when authorized;
   otherwise preserve the tested working state and patch without committing.
   For rejected or inconclusive results, save evidence and the candidate patch, then remove only
   this attempt's changes. An inconclusive result does not become the next baseline.
5. **Record and repeat.** Append the ledger entry and validate the Task edits.
   Use the accepted result as the next baseline. Stop at the target or run limit.

If progress is blocked, report the blocker and next useful observation.
Report the scoped original baseline, final result, delta, attempt verdict counts, accepted
revisions,
remaining gap, and Task ledger location.
