# Investigation

Use for behavior, rationale, impact, or a decision recommendation. The endpoint is a cited answer.

1. `agent:workflow-coordinator`: State the inferred question and assign source inspection through
   `agent:source-investigator` using [how](../../how/SKILL.md) for execution facts,
   [why](../../why/SKILL.md) for rationale, and [change-impact](../../change-impact/SKILL.md) to
   `agent:impact-investigator` for consequences and reuse.
2. `agent:source-investigator`: Investigate only the missing facts. Reuse current findings. A narrow
   question can stay with you; delegate distinct source angles when the investigation needs them.
3. `agent:acceptance-checker`: Prove the pivotal claim with existing code or authorized read-only
   observation where practical. Distinguish source evidence, runtime evidence, inference, and
   missing information.
4. `agent:evidence-synthesizer`: Give your judgment and its reasons. For alternatives, compare
   consequences for the consumer and maintainer. Say when the premise is wrong; agreement is not the
   goal.
5. `agent:workflow-coordinator`: Return the answer. If repair or design was also requested, carry
   these findings to that next phase. Investigation alone does not change code, commitments, or
   delivery state.

**Reply:** the answer, evidence anchors, recommendation when relevant, and remaining uncertainty.
