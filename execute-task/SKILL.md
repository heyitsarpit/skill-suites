---
name: execute-task
description: >-
  Deliver one bounded workflow Task as mergeable code with acceptance evidence.
  Use for features, integration changes, and repairs; establish or revise Specs when needed.
disable-model-invocation: true
metadata:
  kind: procedure
---

# Execute Task

Use the supplied environment, write scope, and integration base. The orchestrator owns setup,
worker assignment, and integration strategy. Use [workflow-cli](../workflow-cli/SKILL.md) for
artifact mechanics. Sustained performance tuning belongs to [hillclimb](../hillclimb/SKILL.md);
this procedure can deliver its functional prerequisites.

## Phase agents and iteration

The coordinator delegates the two phases and maintains the shared Task. Reuse coworkers across
iterations; give each the current artifacts, agreed acceptance criteria, and bounded write scope.
The human retains objective alignment.

| Phase             | Agent        | Returns                                |
|-------------------|--------------|----------------------------------------|
| Pre-code planning | Design agent | Assessed impact and settled contracts  |
| Implementation    | Coder        | Mergeable code and acceptance evidence |

The coder returns evidenced contract gaps or changed assumptions to the design agent.
That agent reassesses through to-spec when needed and returns reconciled contracts to the coder.
The coordinator records evidence and limitations in the Task; avoid concurrent artifact writes.

## 1. Pre-code planning

The design agent reads the Task, Plan references, acceptance criteria, prerequisites, and Git state.
If no bounded Task exists, use [to-task](../to-task/SKILL.md) first.
Confirm blockers are resolved and account for existing work before changing code.

Use [change-impact](../change-impact/SKILL.md) to establish affected boundaries, reuse, and
downstream consequences. Scale investigation to the request; a small diff can have large impact.

- If impact is small, contracts remain unchanged, and consequential assumptions are settled,
  proceed without a Spec design cycle or broad Spec study; verify the affected behavior directly.
- Otherwise, a design agent uses [to-spec](../to-spec/SKILL.md) before affected implementation.
  Read relevant existing Specs alongside code, including integration dependencies; establish
  missing contracts or revise stale ones. Apply to-spec's selection rule, not a whole-stack sweep.

Specs describe intended contracts; code and checks establish current behavior. Resolve disagreement
rather than choosing silently. Objective-level conflicts return to the human;
pause only affected work.

## 2. Implement to a mergeable state

The coder delivers code ready to merge: acceptance demonstrated, required checks passing,
and material blockers resolved. Apply [testing-policy](../testing-policy/SKILL.md) to the tests.
Code review and merging happen downstream.
