---
name: principle-fix-root-causes
description: >-
  Trace a reproduced symptom to its failure mechanism before choosing a repair.
  Apply when debugging crashes, regressions, restart failures, or recurring workarounds;
  verify the bounded repair rather than merely suppressing the symptom.
metadata:
  kind: principle
---

# Fix Root Causes

When debugging, trace the problem to its demonstrated failure mechanism.
For an authorized repair, fix that cause at its responsible owner or boundary.
For material diagnosis findings, apply
`policy-records`: compare the cause with
recorded commitments
and keep reproduction and causal evidence in the Task.

**Why:** Symptom fixes accumulate. Each workaround makes the system harder to reason about,
and the real bug remains. Root-cause fixes can cost more upfront but reduce total debugging work.

**Pattern:**

- Reproduce first. Keep the inputs, conditions, and observed failure.
- Ask "why" until the evidence connects the symptom to the failing owner, transition, or boundary.
  Distinguish an observed mechanism from a hypothesis; a plausible story is not confirmation.
- Do not add guards merely to silence a crash. Validation that enforces a real boundary or
  invariant may be the correct repair; prove why it belongs there.
- A long workaround explanation is a signal to investigate, not proof that the code or comment
  is wrong. Preserve documented compatibility and operational constraints.
- Check for the pattern, not just the instance. Search related paths; repair within agreed scope
  and return wider instances as evidenced work rather than silently expanding the task.
- When stuck, instrument. Read the actual error and observe the relevant state; do not guess.

## Restart bugs: suspect state before code

When something fails after restart, inspect persistent state: configuration, caches, lock files,
and serialized values. If resetting an isolated copy restores behavior, prioritize state validation
as a hypothesis. Do not delete the user's state or treat a reset alone as proof of the cause.

## Verify the repair

Use `policy-testing` for regression evidence.
Report the reproduction, demonstrated cause, affected guarantee, and proposed repair.
For a missing guarantee, propose the property that prevents the relevant failure family and
who would enforce it; proposing it does not establish an agreed contract.
Preserve the causal evidence and limits even when the repair needs no Spec change.

## Merged from `attack-the-premise`

Verbatim content of the archived `attack-the-premise` package. A later rewrite integrates it.

## Attack the Premise

When two or more fixes sharing one premise fail the same gate, suspect the premise, not just
the fixes. Each failure under a shared premise is evidence about that premise.
When the challenged premise affects recorded intent, apply `policy-records`: identify its Plan decision, Spec guarantee,
or Task approach; retain the failed attempts and discriminating evidence in the Task while
considering a proposed reversal. An unrecorded hypothesis is not an agreed commitment.

**Pattern:**

- **Write the premise down.** State the one sentence every failed fix assumed and the gate that
  still fails. Keep the attempts and their evidence available.
- **Take a census before the next fix.** For an imbalance, count it per actor across comparable
  runs. The census shows which actors hold the imbalance, not merely its total size. Make it
  rerunnable in accordance with `principle-make-work-rerunnable`. For
  another failure shape, choose an observation whose result distinguishes the competing causes.
- **Read the skew.** If the same few actors hold most of the imbalance on every run, inspect what
  assigns them that role. Confirm the assignment mechanism before calling it the cause, in
  accordance with `principle-fix-root-causes`.
- **Remove the asymmetry instead of compensating for it** when the role assignment is confirmed
  as the cause. Rotating, randomizing, or moving the role may address it. A shared pool, batched
  hand-off, or periodic rebalance may leave the assignment intact and add work on every run.
  Preserve required ordering, fairness, and ownership; a proposed alternative still needs proof.

**Stop:**

- Do not start another fix under the same premise before writing it down and obtaining the
  discriminating observation. If observation is blocked, report what is needed.
- An even census does not support the persistent-skew hypothesis. Look elsewhere and retain
  the census as evidence; it does not prove every assumption correct.
- Keep the next experiment bounded in scope and resources. If evidence changes the objective or an
  agreed constraint,
  return that decision to the human rather than silently relaxing the gate.

This principle questions a fact the current design assumes. It does not require rebuilding
the whole design. State the premise's source, failed attempts, discriminating observation,
and proposed implication; failure alone does not authorize a reversal.
