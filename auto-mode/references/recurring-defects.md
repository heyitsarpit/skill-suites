# Prevent recurring project defects

Find recurring mistake classes in this repository and change the structure that permits them.
Prove the enforcement rejects a past mistake and accepts valid behavior.

Load this method when repeated corrections, reverts, or review defects show a failure class and
the requested work includes investigating or preventing it. Auto-mode owns routing this work;
[execute-task](../../execute-task/SKILL.md) owns implementation.
Reusable skill lessons belong to [reflect](../../reflect/SKILL.md).

## Investigate and enforce

1. **Find the classes.** Read relevant corrections, reverts, review findings, Task evidence, and
   current code. Group repeated failure mechanisms with concrete examples. Prioritize recurrence
   and consequence. A single incident is a candidate, not proof of recurrence.
2. **Establish the rule and repair scope.** Name the agreed requirement and its authority.
   Apply [keep-intent-aligned](../../keep-intent-aligned/SKILL.md) for proposed rules that change
   recorded intent. A local preference does not become a universal rule through repetition.
3. **Select structural enforcement.** Apply
   [encode-lessons-in-structure](../../encode-lessons-in-structure/SKILL.md) to choose the strongest
   practical mechanism and retain only judgment-dependent guidance. Use
   [to-spec](../../to-spec/SKILL.md) for consequential design changes and execute-task for bounded
   implementation. Return unexplained repeated repair failures to
   [attack-the-premise](../../attack-the-premise/SKILL.md) before another attempt.
4. **Prove rejection and acceptance.** Demonstrate that enforcement rejects a representative past
   mistake and preserves legitimate behavior. Follow [testing-policy](../../testing-policy/SKILL.md)
   for regression checks. Compare local and CI invocation where applicable. A spelling ban or
   suppression does not establish correctness; an exception must preserve the rule or return to
   its authority.
5. **Retain the evidence.** Link the requirement, mechanism, proof, rationale, and necessary
   exceptions from the owning Spec or Task. Use workflow/docs/ or existing locations for substantial
   supporting reports. Remove redundant guidance only after its obligation is enforced.

Return each class with evidence, selected enforcement, why stronger options did not work, checks,
and remaining limits. If enforcement is unreliable, return a bounded follow-up rather than claiming
the mistake is impossible. Recurrence does not authorize commits, repository-wide policy changes,
existing-test deletion, or changed objectives.
