---
name: explain-how
description: >-
  Explain how existing software works: architecture, runtime flow, protocols, and current
  ownership. Use for "how does X work" or a code walkthrough. Use why for motivation;
  change-impact investigates where a requested change belongs, reuse, and downstream safety.
metadata:
  kind: procedure
---

# How

Explain how existing software works. Trace architecture and runtime flow to build a mental model
for a senior engineer joining the subsystem. Skip line-by-line source narration.
Direct invocation returns an explanation; it does not start planning or create workflow artifacts.

Agents inspect code without modifying it.
Reuse supplied findings and relevant Specs. Specs describe intended contracts; trace current code
and distinguish source inspection from executed behavior. Expose disagreements and uncertainty.
Missing Specs do not block an explanation. Use why for historical motivation.
For an assigned investigation angle, read [explorer guidance](references/explorer-prompt.md).
Apply it to the supplied question and angle. Return evidence and gaps without entering the
complexity procedure below, spawning explorers, or synthesizing an explanation.
Human-facing synthesis is needed only when an explanation is requested; do not restart a
whole-subsystem investigation.
Use `policy-writing` when drafting the requested explanation; skip it for evidence-only work.

## Step 1. Assess Complexity

If the scope is ambiguous, state your interpretation and explore. The user can redirect.

- **Simple** (a single module, a small utility, a narrow question such as "how does function X
  work"): explore and explain in a single pass. Go to Step 2b.
- **Complex** (a subsystem spanning multiple files or services, a cross-cutting feature, a full
  architectural overview): use Step 2a for parallel exploration or Step 2b for serial exploration.
  If supplied findings already cover the question, go to Step 3.

When in doubt, take the simple path.

## Step 2a. Explore (complex questions only)

Decompose the question into 2 to 4 exploration angles, each a distinct slice of the subsystem. Spawn
all explorers in a single message:

Each explorer owns one angle and returns source locations, runtime flow, and unresolved gaps.

Each explorer gets the prompt in `references/explorer-prompt.md` with its angle filled in. Then go
to Step 3.

## Step 2b. Direct Explain (simple or serial questions)

Combine exploration and explanation using `references/explainer-prompt.md`.
For bounded internal findings, return relevant facts and stop.
Otherwise go to Step 4.

## Step 3. Synthesize (complex questions only)

For a requested explanation, synthesize every explorer's findings using
`references/explainer-prompt.md`.
For bounded internal findings, return them without a full explanation.

## Step 4. Present

Present the explanation with light edits for clarity or context.

## Output Format

The explanation uses the sections defined in `references/explainer-prompt.md`, dropping any that do
not apply: Overview, Key Concepts, How It Works, Where Things Live, Gotchas.

## Merged from `teach`

Verbatim content of the archived `teach` package. A later rewrite integrates it.

Use `policy-writing` before drafting or revising prose.

## Teach

Explain what a thing is, how it works, and why it is built that way, in one plain account at the
person's pace. The goal is understanding, not changing the software.

Teach sits on top of `explain-how` and `explain-why`.
Blend their findings into
one explanation, lead with what matters to the person, and go deeper when asked.
Reword freely for teaching, except for why's confidence language: its hedges are findings,
not style. Reuse supplied findings; missing rationale is a gap, not permission to invent intent.

1. **Choose what they need to understand.** Read why they are asking and what they already know
   from the conversation, rather than quizzing them. Adjust depth to whether the reader is changing,
   reviewing, debugging, or learning the subsystem. Skip what they plainly already know.
2. **Let how and why do the work.** Read code to orient yourself, then apply the relevant skill.
   For a subsystem, use both; one may suffice for a small question. Independent investigations can
   run in parallel.
   Limit the investigation to the question and relevant sources; reuse existing evidence.
   Distinguish intended Spec contracts from current code; preserve unresolved conflicts.
3. **Start with a plain definition.** Name the thing and what it does, then tie it to this case.
   Explain the problem it solves, then its mechanism, rationale, and relevant edge cases.
   Walk through what happens as the consumer uses it when that makes the mechanism clearer.
   Listing functions and constants is reference, not teaching. Give the smallest complete answer
   first, a sentence or two, then let the reader ask for another layer. For a requested walkthrough
   or a one-shot explanation, give the needed account without forcing additional turns.
4. **Keep it a conversation.** Follow the reader's direction. No quizzes, forced recaps,
   "say it back", announced pauses, or declarations that a part is difficult or important.
   When you would pause, stop and let them respond. Do not turn the explanation into a report
   about which skills or agents ran.
5. **Show when it helps.** Use the relevant code, diff, debugger view, or a small diagram when
   it explains faster than prose. Build a complicated picture in stages rather than presenting
   every moving part at once: first A → B, then add C, then the return edge when relevant.
   Match the medium to the question and available tools. A simple point needs no figure;
   image generation is not required.

Use plain spoken language, concrete mechanisms, and one name per concept. Be tight, not terse;
retain the detail that makes the idea understandable. Do not replace technical qualifications
with a tidier but stronger claim.

**Reply:** the explanation itself, never a report about what you delivered. Lead with the main
point, then the account of what it is, how it works, and what evidence supports its rationale.
Direct invocation does not create Plans, Tasks, or Specs or authorize code changes.
