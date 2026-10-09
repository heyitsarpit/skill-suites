---
name: encode-lessons-in-structure
description: >-
  Turn recurring corrections into structural enforcement instead of repeated instructions.
  Apply when the same mistake or rule keeps returning; prove a representation, type, check,
  metadata setting, or canonical boundary rejects the demonstrated mistake.
disable-model-invocation: true
metadata:
  kind: principle
---

# Encode Lessons in Structure

Encode recurring fixes in mechanisms instead of textual instructions. Every error, human
correction, and unexpected outcome is a learning signal; decide whether it is a one-off or a
pattern before generalizing it.

**Why:** Textual instructions require the reader to notice, remember, and comply. Structural
mechanisms enforce a rule without relying on that cooperation.

## Pattern

When you catch yourself writing the same instruction a second time:

1. Identify the demonstrated mistake and the requirement it violates. Check whether the lesson
   is general or depends on this scope, boundary, or environment.
2. Ask whether a representation, type, static check, metadata flag, runtime check, or canonical
   boundary can enforce it. Pick the strongest applicable mechanism with the least incidental work.
3. Prove the mechanism rejects a real past mistake and accepts valid behavior. A rule that fires
   on correct code is not reliable enforcement.
4. Remove redundant instructions only after enforcement covers their obligation. Keep rationale,
   necessary exceptions, and judgments the mechanism cannot decide.
5. If enforcement requires judgment, keep concise guidance and a concrete failure example.

Agents copy the surrounding code. An unrepresentable state is stronger than a warning to avoid
it; a canonical owner can remove a coordination rule entirely. Choose by what the mechanism
actually establishes, not by the tool's name.

## Close the loop

- Capture the correction and its evidence in the owning Task; do not rely on "I'll remember."
- Apply enforcement within agreed scope or record bounded work to build it. A recurring failure
  does not authorize repository-wide policy changes or a rewrite of existing tests.
- Reconcile material decision and contract changes through their owning Plan and Spec workflows.
  Keep one authority for the rule rather than adding competing copies.

Avoid acknowledging without recording, recording without routing, and repairing one instance
while leaving a demonstrated recurring pattern unexplained.
This principle prevents future mistakes; rerunnable tooling for the current job is a separate need.
