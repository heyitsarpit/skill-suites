---
name: workflow-help
description: >-
  Explain this suite's skills, setup, and troubleshooting, and identify the procedure for a need.
  Use for questions about using the suite; action requests belong to the selected procedure.
disable-model-invocation: true
metadata:
  kind: procedure
---

# Workflow help

Answer the question, link the owning skill, and give one usable example when helpful.
A help question does not authorize execution or configuration.
If the user requests work, use the named procedure or the suite router instead.

Infer the need from the request. Ask one question only when it changes the answer.
Read the target skill before describing its behavior; its current instructions outrank this map.

| Need                               | Start here                                                   |
|------------------------------------|--------------------------------------------------------------|
| Setup or capability gaps           | [setup-workflow](../setup-workflow/SKILL.md)                 |
| Shape the objective                | [planning](../planning/SKILL.md)                             |
| Explain behavior or rationale      | [how](../how/SKILL.md), [why](../why/SKILL.md)               |
| Assess a proposed change           | [change-impact](../change-impact/SKILL.md)                   |
| Record technical contracts         | [to-spec](../to-spec/SKILL.md)                               |
| Decompose work                     | [to-task](../to-task/SKILL.md)                               |
| Implement work                     | [execute-task](../execute-task/SKILL.md)                     |
| Coordinate workers                 | [orchestrate](../orchestrate/SKILL.md)                       |
| Compare candidates                 | [arena](../arena/SKILL.md)                                   |
| Create or audit a verifier         | Read the verification procedures below.                      |
| Tune a measured target             | [hillclimb](../hillclimb/SKILL.md)                           |
| Review a change                    | [review](../review/SKILL.md), currently draft                |
| Recover work or learn from it      | [recall](../recall/SKILL.md), [reflect](../reflect/SKILL.md) |
| Prevent recurring project mistakes | [correct](../correct/SKILL.md)                               |

Use [create-verification](../create-verification/SKILL.md) to build an executable
recipe.
Use [maintain-verification](../maintain-verification/SKILL.md) to audit an existing one.
For entries not listed, read their frontmatter and route by actual responsibility.

## Explain the distinctions

- Principles guide decisions; procedures produce bounded results. Load only relevant guidance.
- Plans hold project direction, Specs hold consequential contracts, and Tasks hold bounded work
  and evidence. [keep-intent-aligned](../keep-intent-aligned/SKILL.md) owns material reconciliation.
- Test policy governs test quality; a verifier supplies concrete project interaction and
  observation.
- Orchestrate dispatches and integrates; arena compares alternatives; review challenges a result.

## Troubleshoot from evidence

Check actual loading when a skill was missed. Supporting skills are explicit-only; do not promise
that a slash command, persistent mode, or routing syntax works identically in every harness.
For stale verification, identify the failed recipe and observed result before recommending upkeep.
For worker conflicts, inspect write ownership and integration revisions before suggesting more
agents.
Do not invent public URLs, installation commands, model names, or a complete reviewer family.
