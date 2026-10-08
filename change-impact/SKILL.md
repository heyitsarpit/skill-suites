---
name: change-impact
description: >-
  Investigate an engineering request, tentative direction, or diff: locate existing code and
  reuse opportunities, assess what could break, and prove pivotal safety facts with real code.
  Use before design or implementation, or to assess a consequential change.
disable-model-invocation: true
metadata:
  kind: procedure
---

# Change Impact

Find where an engineering change belongs and what it could break, before it ships.
Start from a request, tentative direction, or diff; a finished design is not required.

Companion to [how](../how/SKILL.md) and [why](../why/SKILL.md). How tells you what the code does.
Why tells you why it's shaped that way. Change impact explores the affected code and consequences
together. Reuse existing findings; use how or why only for missing facts affecting the assessment.

Listing the callers is not the job. The agent can grep those in a second. The job is the breakage
grep won't show you.

## Don't trust your own writeup

A change-impact writeup that sounds right is worthless. It reads as convincing whether or not it's
true. So don't hand back the writeup. Find the one or two facts the whole thing depends on and prove
them by running code.

### How sure are you

For each fact the change's safety depends on, get it as far down this list as is cheap, and say
where it stopped.

1. You said so. Worthless on its own.
2. You pointed at the line. A real `file:line`, or the library's own source.
3. You showed the bad case can't happen. You walked the failure step by step and it doesn't reach.
4. You ran it. A script or test that calls the real code and fails loud if you're wrong.
5. You reproduced it in the running app.

Step 4 is usually one small script that imports the same library the app ships and calls the exact
function you're worried about.

## Steps

1. Explore the request or change through [code exploration](references/code-exploration.md).
   Locate boundaries, protocols, owners, and reuse options while tracing possible consequences.
   For a diff, inspect added, changed, and deleted symbols, including implicit behavior changes.
   Read relevant Plans, Tasks, and Specs; distinguish intended guarantees from current behavior.
   Use why's code-anchor step for local history and rationale when needed.
2. Find the one fact it's safe because of. Most changes that look risky are safe because of a single
   fact, like "this call only drops already-dead cache entries and does nothing else". Find that
   fact. If it holds, most risky cases are cleared at once. Spend your time here, not on a long list
   of maybes.
3. Look where grep stops. Read the source of the library you call, and check its pinned version and
   any local patch. Work out when things run: microtasks, unmount and teardown, Solid versus React.
   Follow what a symbol search misses: the JSON an API returns, a DB column, a wire format, another
   language reading the same bytes, a feature flag, code three hops downstream.
4. Be honest about each risk. Give it a real chance of happening and a real cost if it does. Keep
   the risks you confirmed. List the ones you checked and cleared separately. Same rules as `why`.
   Cite a real `file:line`, a search that finds nothing is still an answer, and never make up a
   caller or an API.
5. Prove the one fact. Write a script or test that runs the real code, run it, and paste what
   happened. Apply [testing-policy](../testing-policy/SKILL.md) to checks. For a proposal, prove
   current semantics and mark what still needs proof from the implementation. Revisit exploration
   when a risk changes scope or reuse. Scale checks to consequential claims.

## What to hand back

- **What it does.** The request or change, affected boundaries, and justified reuse recommendation.
- **The one fact it's safe because of.** State it, say which step you got it to, and show the proof.
  If you couldn't prove it, write unproven.
- **Risks.** Each names how it breaks, the `file:line`, how likely and how bad, and how to check.
  Paste the proof for the ones that matter.
- **Cleared.** What you checked and why it's fine.
- **Before you merge.** The cheapest test or repro that catches the real bug, including the script
  you wrote.

Tie proof to its revision and conditions. Recheck when the implementation or those conditions
change. The caller records durable findings in the relevant Task or Spec; no separate report file is
required. A direct request returns the assessment without creating workflow artifacts.
To-plan owns agreed decision changes; to-spec owns contract changes; Task records retain run
evidence.
Cite real code. The calling workflow owns subsequent design, review, and delivery.

**Reply:** the writeup above, with the one safety fact either proven or marked unproven.
