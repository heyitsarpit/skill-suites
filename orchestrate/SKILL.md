---
name: orchestrate
description: >-
  Coordinate bounded workers across independent slices or a declared race. Own environments,
  dispatch, integration, and coverage evidence. Use for parallel work or a multi-task program;
  do not add coordination layers to work one agent can finish directly.
disable-model-invocation: true
metadata:
  kind: procedure
---

# Orchestrate

Fan out N workers over separate slices or a declared race. Read every result, integrate verified
outputs, and return one report. The coordinator owns assignment, shared resources, and integration.
Use available agent tools and configured models. If delegation is unavailable, work serially and
report the lost independence or coverage.

For an explicit pause or required handoff, use [the checkpoint procedure](references/pause.md).

## 1. Frame

1. State the done predicate, returned artifact or report, scope, run budget, and stopping condition.
   Read current Plans, Tasks, Specs, Git state, and linked supporting evidence. Use
   [to-task](../to-task/SKILL.md) when agreed work needs decomposition.
2. Choose slices, a race, or both. For a race, declare first verified pass or rank all before
   dispatch. First pass fits only when one worker can satisfy the whole outcome. Arena's calling
   workflow owns candidate synthesis.
3. Set total workers N from the request or work shape. Choose models from configured assignments.
   Set concurrency separately from available resources and the run budget.
4. Select ready slices with resolved prerequisites. Assign separate checkouts or disjoint write
   paths and name the integration base. Preserve dirty work. One owner controls shared runtimes and
   writes.
5. Give each worker the [standalone brief](references/worker-brief.md), including upstream findings.
   For a novel workflow, verify one representative slice before expanding dispatch.

## 2. Fan out

Dispatch ready workers concurrently within the chosen limit. Recompute readiness as prerequisites
finish. A failed prerequisite blocks its consumers. Add sub-coordinators only when needed to manage
the work. Continue independent work when another branch is blocked.

Use [execute-task](../execute-task/SKILL.md) for implementation and [review](../review/SKILL.md) for
independent implementation review. Review remains draft; state specialist coverage limits. A small
slice may use an adequate executable check.

Keep bulk logs, captures, and large documents in accessible artifacts.
Assign bounded inspection when useful; require cited findings and evidence paths rather than raw
dumps.
Inspect consequential evidence directly before accepting a summary.

Require PASS, ISSUES, or BLOCKED with evidence. Workers report every defect they can prove, changed
paths, revision, checks and conditions, and unresolved work. Record dropouts as coverage gaps.

## 3. Aggregate and integrate

Inspect every worker's output and check results against its acceptance criteria and revision. For
measurements, check the revisions and sampling conditions named in the brief. Request one corrected
report when required evidence is missing; a second miss remains a gap. Every required slice needs a
result. Apply the declared race rule; a gap never counts as a pass.

Integrate verified outputs through the declared base and strategy. Serialize shared artifact and Git
writes; workers do not rebase shared branches. Recheck assembled behavior and invalidate evidence
changed by integration or contract revisions.

Before retrying failed work, name the cause and what the next attempt changes. Stay within the run
budget. Stop dispatch that would repeat a failed assumption.

## 4. Report

Return a compact result table, evidenced issues, checks, integrated revision, gaps, and dropouts.
For a race, include the selection rule and why the chosen result satisfies it. Do not paste raw
dumps.

Apply [keep-intent-aligned](../keep-intent-aligned/SKILL.md) when findings change recorded intent or
leave material work unresolved. Route changes to their owners; keep material execution findings and
evidence in the owning Task. Use [workflow-cli](../workflow-cli/SKILL.md) for mechanics. On
continuation, check revisions and worker status before accepting delayed results. Clean up only
owned resources. Merge, deploy, publish, or start persistent monitoring only when authorized.
