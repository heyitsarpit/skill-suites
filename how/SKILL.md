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

Explore the codebase to answer "how does X work?" questions. Produce architectural explanations at
the level of a senior engineer onboarding onto a subsystem, enough to build a working mental model,
not so much that it reads like annotated source code.
Direct invocation returns an explanation; it does not start planning or create workflow artifacts.

Use the harness's available delegation tools and configured model choices. Agents inspect code
without modifying it. If delegation is unavailable, perform the same bounded roles sequentially.
Reuse supplied findings and relevant Specs. Specs describe intended contracts; trace current code
and distinguish source inspection from executed behavior. Expose disagreements and uncertainty.
Missing Specs do not block an explanation. Use why for historical motivation.
When called by change-impact, return the bounded runtime findings and gaps. Human-facing synthesis
is needed only when an explanation is requested; do not restart a whole-subsystem investigation.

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

Use one explainer agent that explores and explains in one pass.

Build its prompt from `references/explainer-prompt.md` without the explorer-findings section. Go to
Step 4.

## Step 3. Synthesize (complex questions only)

Once all explorers have returned, give one explainer agent their findings to synthesize.

Build its prompt from `references/explainer-prompt.md` with every explorer's findings filled in.

## Step 4. Present

Present the explainer's output to the user. Light edits for clarity or context from the conversation
are fine. Do not substantially rewrite it.

## Output Format

The explanation uses the sections defined in `references/explainer-prompt.md`, dropping any that do
not apply: Overview, Key Concepts, How It Works, Where Things Live, Gotchas.
