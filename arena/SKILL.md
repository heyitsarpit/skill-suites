---
name: arena
description: >-
  Compare independent candidates for one consequential design or artifact, select a base,
  incorporate compatible ideas, and verify the synthesis. Use when alternatives merit comparison,
  not as a mandatory step for routine design or implementation.
disable-model-invocation: true
metadata:
  kind: procedure
---

# Arena

Give candidates the same problem and constraints. Compare their actual artifacts against one rubric.
Candidate agreement is supporting evidence, not proof of correctness.

## Compare and synthesize

1. Define the deliverable, consequential uncertainty, acceptance criteria, and bounded budget.
   Derive a task-specific rubric before generation. Give candidates the requirements and criteria;
   they must not need to guess hidden obligations. Skip comparison when the approach is already
   clear.
2. Use [orchestrate](../orchestrate/SKILL.md) for independent candidate outputs and isolated writes.
   Each candidate returns its artifact, evidence, assumptions, and rejected alternatives.
   Use configured models; diversity is useful when available, never a prerequisite invented here.
3. After candidates stop writing, have an independent read-only judge apply the rubric.
   The coordinator also reads every artifact. Resolve disagreements against evidence, not votes.
   If independent judgment is unavailable, disclose that limitation; do not label self-review
   independent.
4. Select a base and incorporate only compatible improvements from the other candidates.
   Preserve one coherent model. Under-specified requirements need clarification, not averaged
   designs.
   A dropout leaves a comparison gap; state it before claiming coverage of alternatives.
5. Verify the synthesized artifact against the original criteria, including combined behavior.
   Candidate checks do not establish that the synthesis works. Return failed checks to design or
   repair.

Use [to-spec](../to-spec/SKILL.md) to reconcile consequential technical contracts.
For a material change to recorded intent, apply
[keep-intent-aligned](../keep-intent-aligned/SKILL.md) and route it to the owning workflow.
Selection does not make an agent proposal a human decision.

Return the selected artifact, rubric conclusions, adopted and rejected ideas, comparison gaps,
and synthesis evidence. Record material reasoning in the owning Task or Spec's supported prose;
do not require a separate synthesis ledger or automatically commit candidates.
