---
name: hillclimb
description: >-
  Build and validate a measurement harness, then iteratively improve performance toward an agreed
  target using selected diagnostic tools. Use for sustained tuning, rather than a one-off fix.
disable-model-invocation: true
metadata:
  kind: procedure
---

# Hillclimb

## Establish the run

Read the owning Task and its Plan references. Confirm the target, units, stopping condition,
workload, environment, selected diagnostic tools, regression checks, invariants, and run budget.
Surface missing commitments before tuning. Do not substitute another metric or relax the target.

Inspect HEAD, existing changes, and prior performance commits with their evidence.
Identify each measured code state by commit, plus a saved patch for uncommitted changes.

## Build and validate the harness

1. Build or adapt one repeatable command for the workload and metric.
   Verify correct outputs and completed work inside the timed region. Report errors and work counts.
   Match builds, settings, and warmup conditions between baseline and candidate.
2. Prove **harness sensitivity** using a controlled workload change or deliberate slowdown
   near the target's scale. Repeated runs must distinguish it from noise before tuning begins.
3. Report sample count, median, and variation. Alternate baseline and candidate runs against drift.
   Collect profiles separately when their overhead distorts timing.
   Record a baseline and passing regression checks, then freeze the harness and sampling method.

The harness owns a TSV measurement file. Provide an explicit per-run append option.
Every invocation prints results; appending samples or summaries is optional per run.
The script calculates sample count, median, range, errors, work counts, and comparison deltas.
The TSV can retain detailed samples and run metadata. It may be ignored or deleted later.
Do not make durable Task evidence depend on this file surviving.

If measurement conditions change, repeat sensitivity checks and establish a new baseline.
Preserve earlier evidence and explain the change; do not compare incompatible runs.

## Task experiment ledger

Use [workflow-cli](../workflow-cli/SKILL.md) for edits and validation.
Put the run contract in `description` and target criteria in `acceptance`.
Include the baseline revision, measurement commands, harness revision, and sensitivity evidence.
Use supported `derives_from` and `satisfies` fields for Plan links.

After deciding an attempt, append a dated `comment`, including rejects and inconclusive results.
Record the hypothesis, change, regression checks, interpretation, and verdict for every attempt.
Only when an accepted slice is committed, add a self-contained numeric summary:
metric and units; baseline/candidate medians, min/max ranges, and sample counts;
absolute and percentage delta; errors and completed-work counts on each side.
Record conditions and code/harness revisions alongside it, without citing disposable TSV.
The following example is a committed slice; omit numeric fields for uncommitted attempts.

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

1. **Observe.** Read the ledger, then use diagnostics to locate the current limiter.
   Name the mechanism the change should improve. Revisit rejected ideas only with new evidence.
2. **Change.** Make one bounded attempt. Do not stack unmeasured changes.
3. **Compare.** Run the frozen harness against baseline and candidate, then run regression checks.
4. **Keep or reject.** Keep only gains beyond noise that preserve invariants and pass the checks.
   Review the diff and commit only the accepted change's files.
   Otherwise preserve candidate evidence and remove only the attempt's changes.
   Mark uncertain results inconclusive.
5. **Record and repeat.** Append the ledger entry and validate the Task edits.
   Use the accepted result as the next baseline. Stop at the target or run limit.

At a plateau, inspect the limiter again. If progress is blocked, report the next useful observation.
Report the scoped original baseline, final result, delta, attempt verdict counts, accepted commits,
remaining gap, and Task ledger location.
