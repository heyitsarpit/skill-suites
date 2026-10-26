---
name: playbook-plan
description: >-
  Plan a feature or project: interview the user, record outcomes, decisions with their reasons,
  and verification targets in the Plan (the project's ADR), offer prototypes for unsettled
  choices, break the approved Plan into Tasks, and start its route. Stops before Specs and code. Use for "plan X", a new feature, or an idea
  that needs shaping.
metadata:
  kind: playbook
  uses: [interview, to-plan, prototype, to-task, change-impact]
  applies:
    - principle-design-for-verification
    - principle-design-for-performance
    - policy-records
    - policy-authority
    - policy-delegation
---

# Plan

- **Reads:** the request, existing Plans, Tasks, and Specs, and the code where it matters.
- **Writes:** a Plan, an Epic with Tasks, and the work's route. The Plan is the project's
  Architecture Decision Record (`policy-records`): it keeps every decision, its reason, and its
  consequences for the life of the project.
- **Endpoint:** an approved Plan, drafted Tasks, and a route. Then stop.
- **Skills:** this playbook is only the outline. Before each step, open the `SKILL.md` of the
  skill it names, in the folder next to this playbook (`<skills-root>/NAME/SKILL.md`), and
  follow that method. Also open the principles and policies listed under its
  `metadata.applies`. Do not run a step from this outline alone.

A mechanical, bounded change needs no new Plan; say so and recommend `playbook-build` with a
single Task instead.

## Steps

1. **Settle intent.** Run `interview` for unsettled outcomes, constraints, and product choices.
   Reuse intent already settled in records or the conversation. Investigate discoverable facts
   with `change-impact` instead of asking the user.
2. **Record the Plan.** Run `to-plan` to record outcomes, decisions as ADR entries (choice, reason,
   consequences, rejected alternatives), constraints, and questions. Record settled decisions
   only; proposals stay questions until the user decides.
   Give every in-scope outcome Verification targets with scenarios and pass conditions.
   For performance-sensitive outcomes, record the workload and budget as Verification targets.
3. **Offer prototypes for empirical choices.** When an unsettled choice can be settled by
   observation, offer a `prototype` with its question, time estimate, and recommendation. Build it
   only when the user chooses it. Reuse settled direction and existing evidence. Run behavioral
   alternatives through one repeatable recipe; when constraints change, recheck the affected
   observations with the smallest probe that fits the budget, and keep failed evidence.
   Involve the user in product preferences, not in facts a run can
   establish. Record material results through `to-plan`.
4. **Get Plan approval.** Present the Plan and wait for approval before Tasks. Reuse approval of
   unchanged content.
5. **Draft Tasks.** Run `to-task` with the approved Plan. Each Task is a narrow complete path
   with acceptance, write scope, evidence location, and real blockers only. Every required Plan
   Verification target has work, or an explicit deferral that stays visible. Include work for
   missing verification tools. Do not turn every layer into its own Task or manager. Task creation
   needs no approval. When the user also asked for module contracts, recommend `playbook-specify`
   before refining Tasks.
6. **Start the route.** Create `workflow/routes/<epic>.md` from the router's route template:
   mark Plan done with its path, and add the likely next steps with their triggers. Typical:
   Specify, Build, a performance pass when the Plan has budgets, Ship.

If you delegate a step, follow `policy-delegation`: hand over installed skill paths, not names.

## Return

Plan, Epic, Task, and route paths; open questions and gates; prototype results; validation output;
and the recommended next playbook, usually `playbook-specify`. Do not start it.
