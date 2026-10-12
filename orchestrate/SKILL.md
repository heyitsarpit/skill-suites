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

Assign ready slices to bounded workers. Read their evidence, integrate verified outputs, and check
the assembled result. The coordinator owns assignment and integration; workers own deliverables.
Use the harness's available delegation and configured models; do not invent tools or model rosters.
If delegation is unavailable, execute serially and disclose the missing independence or coverage.

## Frame and prepare

1. State the outcome, acceptance evidence, run budget, and stopping condition.
   Read current Plans, Tasks, Specs, Git state, and useful prior evidence. Follow linked supporting
   documents in workflow/docs/ or their existing locations.
   Use [to-task](../to-task/SKILL.md) when agreed work needs decomposition.
2. Choose coverage slices, a race, or both. Declare the race rule before dispatch:
   first verified pass or rank all. Candidate synthesis belongs to arena's calling workflow.
   First pass applies only when one result can satisfy the entire assigned outcome.
3. Select ready work with no unresolved prerequisites. Resolve shared write and resource conflicts.
   Supply separate checkouts or disjoint write scopes as needed; one writer owns each artifact.
   Preserve existing dirty work. Read-only workers can share source, but shared runtimes need an
   owner.
4. Give every worker the [brief](references/worker-brief.md), including current upstream findings.
   Choose concurrency from independent work, available resources, and budget; no fixed worker count.
   For a novel workflow, verify one representative slice before expanding dispatch.

## Dispatch and integrate

- Dispatch through available agent tools. Recompute ready work as prerequisites actually finish.
  Keep a bounded rolling window; add sub-coordinators only when one coordinator cannot manage it.
- Inspect each worker's output, changed files, and check results against its acceptance criteria
  and revision.
  Missing work, failed workers, and uncovered slices remain explicit; do not count them as passes.
- Inspect and integrate verified outputs through the declared integration base and strategy.
  Serialize shared artifact writes and Git mutations. Workers do not rebase shared branches.
  Recheck assembled behavior; invalidate affected evidence after integration or contract changes.
- Before retrying, name why the worker failed and what the next attempt changes.
  Stop when the run budget is exhausted. A failed prerequisite blocks its consumers.
  Stop dispatch that would repeat invalid assumptions; continue independent useful work.

Use [execute-task](../execute-task/SKILL.md) for implementation and
[review](../review/SKILL.md) for independent implementation review.
Review remains draft; state specialist coverage limits rather than claiming a complete review
family.
An existing cheap executable check may suffice for a small slice; do not force a reviewer per
command.

## Keep the shared state usable

Apply [keep-intent-aligned](../keep-intent-aligned/SKILL.md) when findings change recorded intent
or leave material work unresolved. The coordinator routes changes to their owners and records
material execution findings and check results in the owning Task.
Use [workflow-cli](../workflow-cli/SKILL.md) for mechanics. Do not create a competing status ledger.
On continuation, verify current revisions and worker status before accepting delayed results.

Return the outcome, integrated revision, slice results, checks, dropouts, and remaining work.
For a race, include the declared rule and selection evidence. Clean up only resources this run owns.
Merge, deploy, publish, or create persistent monitoring only when the user authorized those actions.
