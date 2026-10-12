---
name: correct
description: >-
  Investigate recurring project mistakes and implement bounded structural enforcement.
  Use after repeated corrections, reverts, or review defects show a failure class.
  Prove the mechanism rejects a representative mistake and preserves valid behavior.
disable-model-invocation: true
metadata:
  kind: procedure
---

# Correct

Fix demonstrated mistake classes in this project. Reusable skill lessons belong to
[reflect](../reflect/SKILL.md); this procedure changes project enforcement within the requested
scope.
Apply [encode-lessons-in-structure](../encode-lessons-in-structure/SKILL.md) for mechanism
selection.

## Find and enforce the class

1. Read relevant corrections, reverts, review findings, Task evidence, and current code.
   Group repeated mechanisms with concrete examples. A single incident is a candidate, not proof
   of recurrence; do not generalize a project-specific preference into a universal rule.
2. Identify the agreed requirement, authority, and allowed repair scope for each class.
   If a proposed rule changes recorded intent, apply
   [keep-intent-aligned](../keep-intent-aligned/SKILL.md) before treating it as settled.
3. Choose the strongest practical enforcement: remove duplicate authority through architecture,
   constrain invalid states with types, reject the pattern with a diagnostic check, or test
   behavior.
   Keep judgment-dependent guidance in prose. Use [to-spec](../to-spec/SKILL.md) for consequential
   design changes and [execute-task](../execute-task/SKILL.md) for bounded implementation.
4. Prove enforcement rejects a representative past mistake and accepts legitimate behavior.
   For regression tests, follow [testing-policy](../testing-policy/SKILL.md).
   Compare local and CI invocation where applicable. Do not add a check that merely bans a spelling.
5. Keep requirement, mechanism, and evidence references in existing Spec or Task prose.
   Preserve necessary rationale and exceptions. Remove redundant guidance only after its obligation
   is enforced; do not invent an agent-rule table, delete existing tests, or rewrite policy broadly.

Prioritize by recurrence and consequence. If enforcement is not reliable, return the gap and bounded
follow-up instead of claiming the mistake is impossible. An exception must preserve the agreed rule
or return to its authority; adding a suppression does not establish correctness.

Return classes and evidence, selected mechanisms, rejected stronger options, checks, and limits.
Repeated correction alone does not authorize commits, repository-wide cleanup, or changed
objectives.
