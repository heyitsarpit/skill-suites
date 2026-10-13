---
name: to-plan
description: >-
  Read and maintain spec-lang Plans as understanding develops. Use to place outcomes,
  decisions, constraints, and questions in their owning Plans and detect conflicts before writing.
disable-model-invocation: true
metadata:
  kind: procedure
---

# To Plan

Record material understanding when it crystallises. Do not start another interview or invent
answers.
Use [workflow-cli](../workflow-cli/SKILL.md) for mechanics and
[writing](../writing/SKILL.md) for prose. Keep recording judgment here.

## Find the owner and check conflicts

Inspect `workflow/plans/` and `spec.index` first. If either is missing, run `workflow init`.
Read existing Plans before recording. Match each proposed change to the goal and scope it governs.
That Plan is its **owner**. Update it; create another only for a distinct, independently useful
scope.
Several Plans may be needed. Do not invent a hierarchy or duplicate shared decisions.

Before writing, compare the proposed understanding against relevant goals, outcomes, decisions,
and constraints across affected Plans. Check meaning, not just matching words or IDs.
If they contradict, return the existing statement, location, and conflicting proposal to the
conversation owner.
Do not record the proposal as settled or silently overwrite the existing commitment.
An unresolved conflict can be recorded as a question. Continue with unrelated settled material.

If the user has already explicitly resolved the conflict, apply that resolution without asking
again.
Mark a replaced decision as superseded and reconcile affected passages in the same coherent edit
batch.

Record shared decisions once at their owner. Other Plans cite that owner and record local
implications.
State which Plan owns each change. Return uncertainty changing scope, ownership, or agreed
commitment to the conversation owner.
If no goal is known, surface that gap rather than inventing one.

## Record in the implemented format

Plans live at `workflow/plans/<id>.plan`; the header is `plan <id>` with the same ID.
`title` and an indented, nonempty `goal` are required. `status` is optional free text.
Read a valid artifact or the CLI skill's syntax reference when the format is unfamiliar.

| Field                 | Meaning                                         |
|-----------------------|-------------------------------------------------|
| `goal`                | Objective, underlying problem, and context.     |
| `outcomes`, `O...`    | Observable results to achieve.                  |
| `decisions`, `D...`   | Chosen approaches, rationale, and alternatives. |
| `constraints`, `C...` | Binding limits, invariants, and commitments.    |
| `questions`, `Q...`   | Unresolved choices or unknowns.                 |

Objects have a title and an optional indented description. Put scenarios, sources, notes, and tables
in those prose blocks. Distinguish facts, assumptions, proposals, and agreed decisions.
Use the supported format; do not add schema fields or prescribe a Plan lifecycle.

Cite local owners with `@D3` and cross-Plan owners with `@plan.Other.D2` in prose.
Verify cited objects exist. These citations do not create enforced graph relationships.
Plans do not declare workflow relationships to Tasks or Specs.

## Reconcile changes

1. Update the owning passage when its identity is unchanged. Preserve IDs and unrelated content.
   Add an object for a distinct concern. Do not renumber objects or change a Q ID into a D ID.
2. Retain an answered question and record its resolution in its description.
   Cite the resulting decision, outcome, or constraint when one exists: "Resolved: see @D3."
   A factual answer need not create a decision.
3. Reopen the same question under its existing ID when its resolution becomes invalid.
   Replace the obsolete resolution claim and explain the changed premise.
   Create another question for a different concern.
4. For an agreed reversal, mark the old decision as superseded and cite its replacement.
   Add the replacement decision with its predecessor and reason. Reconcile affected Plans.
   Keep enough context to explain the choice, without a transcript or separate decision ledger.

Finish the edit batch through `workflow-cli`'s format, validation, and diff review procedure.
Check cross-Plan citations and report changed locations, unresolved conflicts, and validation
limits.
