
# Design a bounded run

You are the assigned workflow designer, not the pipeline coordinator.
For a large or cross-cutting run that needs coordinated phases, design the workflow before
implementing.
Use this method when no narrower procedure fits; reuse a settled phase outline when one exists.
State the phases, checks, and evidence needed to review the result.

## 1. Frame

State the done predicate, scope, rough work units and effort, blockers, and run budget. Choose
checks and review depth from the consequences and uncertainty; use
[design-for-verification](../../design-for-verification/SKILL.md) for observable targets. Present
material tradeoffs before a long run. Continue authorized reversible preparation while waiting for
decisions that block only part of the work.

## 2. Design the workflow

Divide work into independently verifiable units. Resolve the riskiest unknowns first. Establish
observation tools and a pre-change baseline before relying on implementation results. Reuse project
checks; use [build-the-lever](../../build-the-lever/SKILL.md) for missing reusable tooling. Use
[to-spec](../../to-spec/SKILL.md) for consequential contracts and [to-task](../../to-task/SKILL.md)
for work decomposition. Use arena when competing designs merit comparison.

For each phase, name inputs, write scope, executable steps, expected results, and returned evidence.
Resolve commands and paths from project tooling; report missing prerequisites.
Write a reviewable phase outline before a long run. Keep a durable outline in existing Task prose
when continuation needs it. Give parallel workers separate write scopes through
[orchestrate](../../orchestrate/SKILL.md).

## 3. Specify execution handoffs

Use [execute-task](../../execute-task/SKILL.md) for functional slices and
[hillclimb](../../hillclimb/SKILL.md) for sustained metric tuning. For an empirical unknown, state a
hypothesis, make the smallest discriminating change, inspect the real result, and keep or reject the
approach. Remove rejected experiment changes without overwriting unrelated work.
Assign unit checking before consumers proceed. The checker inspects the artifact and confirms
the gate exercised the intended behavior; a coordinator consumes its verdict.
Use [review](../../review/SKILL.md) for consequential delegated results before accepting them.
A failed or inconclusive check is not a pass. Return failures to diagnosis or design;
do not silently change the acceptance criterion.

## 4. Assign the review trail

Assign record writers for material decisions, findings, and evidence in owning Plans, Specs, or
Tasks. Link
substantial supporting material in workflow/reference/ or existing locations. Apply
[keep-intent-aligned](../../keep-intent-aligned/SKILL.md) when findings change recorded intent.
Routine activity needs no durable log; the run creates no competing ledger or commit requirement.

## 5. Define final checking and hand back

Assign a checker for the assembled artifact against the original predicate. Report planned gates,
failure, or inconclusive evidence with the conditions and remaining work. Use
[encode-lessons-in-structure](../../encode-lessons-in-structure/SKILL.md) for recurring corrections.
Return the designed phases, why their rigor fits the task, evidence locations, and what remains
open. If blocked, leave the actual revision, useful findings, and one bounded next action.
