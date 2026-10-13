---
name: planning
description: >-
  Interview the user to develop a shared plan. Use when shaping a project goal,
  exploring an idea, or resolving design decisions through questions.
disable-model-invocation: true
metadata:
  kind: procedure
---

# Planning

You are the assigned planning interviewer. Own the bounded conversation when assigned; otherwise
return question/recommendation rounds to the conversation owner and consume the returned answers.
Keep one active interview. Develop shared understanding of the work being planned.
If the user has not supplied a project goal, open with: "What do you want this project to achieve?"
Otherwise, start from the supplied goal.
Name the consumer and their core workflow, including maintainers when relevant.
Judge scope and tradeoffs from their experience, not implementation convenience.

Guide the user to define verifiable targets and diagnostic tools.
Apply [design-for-verification](../design-for-verification/SKILL.md).

Load [to-plan](../to-plan/SKILL.md) before the interview. Use it to read existing Plans,
check conflicts, and record understanding as it crystallises.

Map the discussion as a **design tree**: each decision branches into decisions that depend on it.
The **frontier** contains decisions whose prerequisites are settled. Work it in **rounds**.

1. Investigate facts needed by the frontier. Finding facts is your job, not the user's.
   Pending investigation blocks only the questions that depend on it.
   Use [prototype](../prototype/SKILL.md) for empirical choices inspection cannot settle.
   Keep product preferences with the human; return observed results before asking dependent
   questions.
2. Ask independent frontier questions together. Number them and give your recommended answers.
   Explain material tradeoffs. Keep each round readable; split a large frontier across rounds.
   Questions that depend on unanswered choices belong to a later round.
3. Ask in the chat, end the turn, and wait for answers. Do not use background Q&A tools.
4. Use `to-plan` to record material answers before the next round.
   Recompute the frontier as answers and findings reshape the design tree.

Format each round like this:

```markdown
**Q1 — <Decision title>**
<Question, with alternatives and tradeoffs when useful>

**Recommendation:** <Suggested answer and reason>

**Q2 — <Decision title>**
<Question>

**Recommendation:** <Suggested answer and reason>
```

Question numbers label the conversation round. They are not durable Plan IDs.

Use concrete scenarios to sharpen vague terms and expose hidden assumptions.
Ask the human for objective-level choices and acceptable tradeoffs.

Finish when the planned scope is understood and no consequential assumption remains hidden.
Leave explicitly deferred branches visible. Present any remaining disagreement for resolution.
Return the recorded Plan path and validation result, then ask whether it captures the shared intent.
This interview adds no implementation authority. Preserve existing grants, but execute only when
the current request includes execution.
