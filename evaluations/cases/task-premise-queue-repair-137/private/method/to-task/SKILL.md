---
name: to-task
description: >-
  Turn a user request and agreed Plans into a graph of bounded, verifiable Tasks.
  Use to decompose work, record acceptance criteria, and expose dependencies and independent slices.
disable-model-invocation: true
metadata:
  kind: procedure
---

# To Task

Read the request, relevant Plans, and existing Epics and Tasks. Inspect code when needed.
Reuse existing work and surface conflicting commitments. Leave technical planning to `to-spec`.
Use [writing](../writing/SKILL.md) for prose. Before the first Task edit, read
[workflow-cli](../workflow-cli/SKILL.md) for supported mechanics and reference syntax.

## Decompose and connect

1. Draft **tracer-bullet slices**: narrow, complete paths to observable results.
   Each slice must be verifiable in its own right, in accordance with
   [design-for-verification](../design-for-verification/SKILL.md).
   Define its behavior, conditions, and acceptance evidence. Include missing diagnostic or check
   tools. Name permitted write paths, executable checks, expected results, and evidence locations.
   Resolve commands from project tooling; keep unavailable prerequisites explicit.
   State independent review and delivery gates only where the agreed outcome requires them.
2. Bound each slice for a fresh agent. Split broad deliverables without arbitrary layer-by-layer
   Tasks.
   Keep design gaps explicit and affected Tasks draft; do not invent implementation decisions.
   For migrations, use an agreed verification boundary rather than choosing a strategy here.
3. Add **blocking edges** only for genuine prerequisites and explain why each is needed.
   List order, phases, shared Plan context, and parent grouping do not imply execution order.
   Preserve independent branches; add an integration Task when assembled behavior needs its own
   check. Sequence necessary shared types, checks, and infrastructure before dependent features.
   Put safe removals before additions when they simplify the base; preserve live consumer contracts.

Independent ready Tasks can be parallelized when they do not contend for shared interfaces or
resources.
Note such conflicts in the description. The orchestrator handles workers, environments, and
execution.

## Record without repeating the Plan

Reuse Epic and phase organization; preserve IDs and unrelated work.
Choose supported statuses and priorities from actual readiness and known priorities.

- `description`: bounded deliverable, local context, scope limits, and prerequisite rationale.
  Add ordered work steps for settled scope, even when unresolved choices keep the Task draft.
  Name the first complete path and its check before expanding.
  Give remaining behaviors separate work/check steps within the same Task.
  For coding Tasks, pair each behavior change with its test.
  End with self-checks and required handoffs. Keep acceptance separate from these actions.
  Do not copy the Spec or invent unresolved architecture.
- `acceptance`: observable completion criteria and required verification or diagnostic evidence.
- `derives_from`: @references to owning Plan decisions, constraints, questions, or other context.
- `satisfies`: @references to the Plan outcomes the Task delivers.
- `blocked_by`: prerequisite Tasks; `parent`: grouping within the same Epic.

For example:

```text
        derives_from [@plan.Example.D1, @plan.Example.C1]
        satisfies    [@plan.Example.O1]
```

Read referenced objects and preserve their meaning. Do not repeat the Plan in Task prose.
Use supported Task fields; do not add technical contracts or Spec relationship fields.

## Finalize the Task files

Run from the repository root. Replace example IDs and paths with the files being finalized.

1. Run `workflow format workflow/tasks/Example/P1.task --write` for each changed Task file.
2. Run `workflow check`. Fix invalid references and graph cycles before continuing.
3. Inspect grouping with `workflow show @epic.Example --tree` and dependency edges with
   `workflow list task --epic Example --json`. Check for unnecessary blockers and in-scope Plan
   outcomes missing a Task's `satisfies` reference.
4. Run `workflow list task --epic Example --ready` to identify independent ready Tasks.
   Use `workflow show @task.Example.T3 --why` when readiness needs explanation.
5. Run `workflow next --epic Example`.
   Return the Task file locations, next Task, and parallel frontier.
