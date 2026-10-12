---
name: execute-task
description: >-
  Deliver one bounded workflow Task as mergeable code with acceptance evidence.
  Use for features, behavior-preserving refactors, integration changes, and repairs.
  Establish or revise Specs when needed.
disable-model-invocation: true
metadata:
  kind: procedure
---

# Execute Task

Plan the slice, delegate implementation, and verify acceptance. Stay responsible for the result.

Use the supplied environment, write scope, and integration base. The orchestrator owns setup,
worker assignment, and integration strategy. Use [workflow-cli](../workflow-cli/SKILL.md) for
artifact mechanics. Sustained performance tuning belongs to [hillclimb](../hillclimb/SKILL.md);
this procedure can deliver its functional prerequisites.
Use [keep-intent-aligned](../keep-intent-aligned/SKILL.md) when material findings affect
recorded intent, contracts, or work; routine implementation steps do not need separate notes.

## Phase agents and iteration

The coordinator delegates the two phases and maintains the shared Task. Reuse coworkers across
iterations; give each the current artifacts, agreed acceptance criteria, and bounded write scope.
If delegation is unavailable, perform the phase responsibilities serially and disclose that limit.
The coordinator leads planning, reconciles contracts, and verifies acceptance.
The human retains objective alignment.

| Phase             | Agent        | Returns                                |
|-------------------|--------------|----------------------------------------|
| Pre-code planning | Design agent | Assessed impact and settled contracts  |
| Implementation    | Coder        | Mergeable code and acceptance evidence |

The coder returns the finding, reproduction or evidence, affected commitment, and proposed repair.
The design agent distinguishes implementation defects from contract gaps or changed assumptions.
Existing guarantees need enforcement repaired; missing guarantees or stale mechanisms go through
to-spec when consequential. Changed project decisions go through [to-plan](../to-plan/SKILL.md).
Return reconciled contracts to the coder; new verification findings re-enter this loop.
The coordinator records each causal finding, its evidence, and next work in the Task.
If repeated repairs share a failed premise, apply
[attack-the-premise](../attack-the-premise/SKILL.md) before another attempt.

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

Implement in bounded slices. Verify each against acceptance criteria before expanding the change.
For behavior-preserving refactoring, use existing behavior checks or capture a baseline before
moving structure. Verify preserved behavior after each move; a type check alone does not prove it.

For an agreed internal API replacement, inventory callers, migrate them, and remove the old path
within the declared migration boundary. Preserve external compatibility commitments.
Give exceptional adapters a removal condition and include cleanup in acceptance checks.
Declare permitted intermediate failures before starting a coordinated migration.
Keep affected behavior checks running. Require all final static and runtime checks
at the migration boundary.

For a bug or regression, apply [fix-root-causes](../fix-root-causes/SKILL.md) before choosing
a repair. If the cause remains unresolved, use [diagnose](../diagnose/SKILL.md).
Reuse supplied reproduction and causal evidence; do not repeat a settled investigation.
The coder delivers code ready to merge: acceptance demonstrated, required checks passing,
and material blockers resolved. Apply [testing-policy](../testing-policy/SKILL.md) to the tests.

## 3. Verify acceptance

Use existing project checks. Apply [runtime verification](../runtime-verification/SKILL.md) to
runtime acceptance. Keep evidence in the Task; return product defects and contract gaps to the loop
above. Code review and merging happen downstream.
