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

Coordinator: deliver one bounded Task using [coordination-policy](../coordination-policy/SKILL.md).
The calling playbook owner keeps coordination; this loop does not require another manager.
Give implementers [their method](references/implementer.md) and acceptance checkers
[theirs](references/task-checker.md); do not assign this coordination procedure to either worker.

## 1. Establish readiness

The assigned designer matches the request to a Task and its relevant Plan/Spec commitments.
Inspect Task blockers and current Git/base/dirty state. Resolve required prerequisites and account
for existing work before implementation dispatch; a matching Task alone is not ready work.
If none matches, ask the Task writer to use [to-task](../to-task/SKILL.md); never substitute
unrelated ready work. The designer uses [change-impact](../change-impact/SKILL.md) for unresolved
boundaries.

For small impact with unchanged contracts and settled assumptions, reuse design and proceed.
Otherwise route consequential gaps through [to-spec](../to-spec/SKILL.md) before affected code.
A bounded unchanged-contract slice can assign design assessment and implementation to one author.
Resolve objective conflicts through the conversation owner; continue unaffected work.

## 2. Implement to a mergeable state

Give the implementer [its method](references/implementer.md), the matching Task, current contracts,
cause/repro findings, write paths, exact base, and checks. Include the installed
[lint reference](../setup-workflow/references/lint.md). Give consumers actual upstream results.
The implementer writes the patch and self-checks; an integration owner handles substantive shared
assembly when needed. One writer owns each shared artifact or Git topology operation.
Repeated failed premises use
[attack-the-premise](../attack-the-premise/SKILL.md) through the assigned investigator.

## 3. Check and record

Assign [Task acceptance checking](references/task-checker.md), reusing current scoped evidence.
Keep required checking independent of the implementer.
Return product defects and missing assigned tests to the implementer; contract gaps to design.
Return objective conflicts through the conversation owner.
Preserve acceptance when repairing findings.
Repeat affected checks after repairs. Changed patches, bases, or dependencies invalidate affected
verdicts; obtain results for the final snapshot.

The assigned record writer stores findings, snapshot, commands, conditions, verdict, and status in
that Task using [workflow-cli](../workflow-cli/SKILL.md). Format and validate the record.
Mark done only when all required Task gates pass. If the Task's acceptance still needs integration
or review by the caller, keep completion pending and return the checked patch and remaining gates.
Apply [keep-intent-aligned](../keep-intent-aligned/SKILL.md) to material commitment/evidence
changes.
Return patch, snapshot, checked acceptance, record locations, and remaining work.
Review and delivery remain downstream when the caller's endpoint includes them.
Return unresolved gates at the Task endpoint or budget; never report them as completed work.
