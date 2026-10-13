---
name: how
description: >-
  Explain how existing software works: architecture, runtime flow, protocols, and current
  ownership. Use for "how does X work" or a code walkthrough. Use why for motivation;
  change-impact investigates where a requested change belongs, reuse, and downstream safety.
disable-model-invocation: true
metadata:
  kind: procedure
---

# How

Coordinator: choose the investigation scope and route the existing explorer/explainer prompts.
Workers receive their prompt and inputs, not this coordination procedure.

Explain how existing software works. Trace architecture and runtime flow to build a mental model
for a senior engineer joining the subsystem. Skip line-by-line source narration.
Direct invocation returns an explanation; it does not start planning or create workflow artifacts.

Agents inspect code without modifying it.
Reuse supplied findings and relevant Specs. Specs describe intended contracts; trace current code
and distinguish source inspection from executed behavior. Expose disagreements and uncertainty.
Missing Specs do not block an explanation. Use why for historical motivation.
When called by change-impact, return runtime findings and gaps relevant to its question.
Human-facing synthesis is needed only when an explanation is requested; do not restart a
whole-subsystem investigation.

## Step 1. Assess Complexity

If the scope is ambiguous, state your interpretation and explore. The user can redirect.

- **Simple** (a single module, a small utility, a narrow question such as "how does function X
  work"): no explorers. One explainer explores and explains in a single pass. Go to Step 2b.
- **Complex** (a subsystem spanning multiple files or services, a cross-cutting feature, a full
  architectural overview): spawn parallel explorers first, then hand off to the explainer. Go to
  Step 2a.

When in doubt, take the simple path.

## Step 2a. Explore (complex questions only)

Decompose the question into 2 to 4 exploration angles, each a distinct slice of the subsystem. Spawn
all explorers in a single message:

Each explorer owns one angle and returns source locations, runtime flow, and unresolved gaps.

Each explorer gets the prompt in `references/explorer-prompt.md` with its angle filled in. Then go
to Step 3.

## Step 2b. Direct Explain (simple questions)

The current owner may explore and explain in one pass; no separate explainer is required.

For a requested explanation, use `references/explainer-prompt.md` without explorer findings.
For bounded internal findings, return relevant facts to the caller and stop.
Otherwise go to Step 4.

## Step 3. Synthesize (complex questions only)

For a requested explanation, give one explainer the completed findings and
`references/explainer-prompt.md`. Include every explorer's findings.
For bounded internal findings, return them to the caller and stop without an explainer.

## Step 4. Present

For direct invocation, present the explanation with light edits for clarity or context.
For a caller-requested explanation, return it to that caller; the caller owns the combined answer.

## Output Format

The explanation uses the sections defined in `references/explainer-prompt.md`, dropping any that do
not apply: Overview, Key Concepts, How It Works, Where Things Live, Gotchas.
