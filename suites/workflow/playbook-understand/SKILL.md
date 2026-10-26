---
name: playbook-understand
description: >-
  Answer a question about existing work with cited evidence: how something works, why it is this
  way, what a change would affect, or where work was left off. Changes nothing. Use for "how does
  X work", "why is it like this", "what would break if", "teach me", or "catch me up". For "where do I start" on new work, use workflow.
metadata:
  kind: playbook
  uses: [explain-how, explain-why, change-impact, catch-up]
  applies:
    - principle-claim-only-what-you-checked
    - policy-writing
    - policy-authority
    - policy-delegation
---

# Understand

- **Reads:** code, records, history, and the conversation.
- **Writes:** nothing in code or records. A briefing or explanation only.
- **Endpoint:** a cited answer with its remaining uncertainty. Then stop.
- **Skills:** this playbook is only the outline. Before each step, open the `SKILL.md` of the
  skill it names, in the folder next to this playbook (`<skills-root>/NAME/SKILL.md`), and
  follow that method. Also open the principles and policies listed under its
  `metadata.applies`. Do not run a step from this outline alone.

## Pick the question

| Question | Run |
|---|---|
| How does it work? Teach me. | `explain-how` |
| Why is it built this way? | `explain-why` |
| Where does a change belong, what can it reuse, what could break? | `change-impact` |
| Where did we leave off? Catch me up. | `catch-up` |

Several can apply; run the ones the question needs, in parallel when independent. For a teaching
request, run `explain-how` in teaching mode and blend in `explain-why` findings.

## Steps

1. **State the question you inferred.** Investigate only missing facts; reuse current findings.
2. **Prove the pivotal claim** with existing code or an authorized read-only observation where
   practical. Separate source evidence, runtime evidence, inference, and missing information.
3. **Give your judgment and its reasons.** For alternatives, compare consequences for the consumer
   and the maintainer. Say when the premise is wrong; agreement is not the goal.
4. **Keep uncertainty.** Return missing or contradictory evidence to its investigation within
   budget. When sources cannot settle it, say so. Never turn a gap into a confident conclusion.

## Catching up

For a pickup, read recent working state first, then the decision anchors behind it (`catch-up`).
Then compare intended and actual work: Git base and head, uncommitted files, Tasks,
Specs, pull requests, and running workers. Separate complete, stale, pending, and unavailable
evidence, and name the first incomplete gate. Do not repeat valid reproduction or design just to
orient yourself. Never assume an old worker identifier is still live. A briefing request returns a
briefing; resuming work needs the user to name it, unless the original request already covered it.

If you delegate a step, follow `policy-delegation`: hand over installed skill paths, not names.

## Return

The answer, evidence anchors, a recommendation when relevant, and remaining uncertainty.
For a pickup: inherited state, what remains valid, the resume gate, the current revision, and open
choices. If repair or design was also requested, recommend the playbook that does it.
