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

Coordinate one bounded Task using supplied scope, environment, graph, tool invocation, and base.
Apply [coordination-policy](../coordination-policy/SKILL.md). The coordinator routes work; assigned
specialists design, build, check, and record it. No extra manager is required for one coherent
slice.

## 1. Establish readiness

The assigned designer matches the request to a Task and its relevant Plan/Spec commitments.
Inspect Task blockers and current Git/base/dirty state. Resolve required prerequisites and account
for existing work before implementation dispatch; a matching Task alone is not ready work.
If none matches, ask the Task writer to use [to-task](../to-task/SKILL.md); never substitute
unrelated
ready work. The designer uses [change-impact](../change-impact/SKILL.md) for unresolved boundaries.

For small impact with unchanged contracts and settled assumptions, reuse design and proceed.
Otherwise route consequential gaps through [to-spec](../to-spec/SKILL.md) before affected code.
A bounded unchanged-contract slice can assign design assessment and implementation to one author.
Resolve objective conflicts through the conversation owner; continue unaffected work.

## 2. Implement to a mergeable state

Give the implementer [its method](references/implementer.md), the matching Task, current contracts,
cause/repro findings, write paths, exact base, and checks. Give consumers actual upstream results.
The implementer writes the patch and self-checks; an integration owner handles substantive shared
assembly when needed. One writer owns each shared artifact or Git topology operation.
Return defects to implementation and contract gaps to design. Repeated failed premises use
[attack-the-premise](../attack-the-premise/SKILL.md) through the assigned investigator.

## 3. Check and record

Assign [Task acceptance checking](references/task-checker.md), reusing current scoped evidence.
Declare independence where required. The coordinator releases consumers only on current passing
verdicts and accounts for outstanding gates; it does not judge the artifact itself.
The assigned record writer stores findings, snapshot, commands, conditions, verdict, and status in
that Task using [workflow-cli](../workflow-cli/SKILL.md). Format and validate the record.
Apply [keep-intent-aligned](../keep-intent-aligned/SKILL.md) to material commitment/evidence
changes.
Return patch, snapshot, checked acceptance, record locations, and remaining work.
Review and delivery remain downstream when the caller's endpoint includes them.
