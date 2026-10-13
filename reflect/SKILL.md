---
name: reflect
description: >-
  Review the active session through Judgment, Tooling, and Divergent lenses. Surface durable
  lessons and propose targeted existing-skill edits or structural enforcement. Use when the
  user says "reflect", or requests lessons from meaningful work or corrections.
disable-model-invocation: true
metadata:
  kind: procedure
---

# Reflect

Find durable lessons in this conversation; route them to skill edits or structural enforcement.

## When to invoke

Invoke when the user says "reflect" or requests a retrospective on meaningful work.
Skip trivial, off-topic, or already-covered conversations where the agent followed the guidance.
One-offs are not learnings.

## Process

### 1. Locate the active transcript

Use the harness's available history interface or explicitly supplied transcript location.
Check that the transcript belongs to this conversation. Do not search unrelated projects' chats.
If the active transcript is unavailable, pass a tight session digest with decisions, corrections,
tool evidence, and source locations. Mark missing evidence; do not reconstruct tool use from memory.

For material project-record gaps or contract findings, use
[keep-intent-aligned](../keep-intent-aligned/SKILL.md) to identify the owning workflow.
Only reusable working-method lessons become skill proposals.

### 2. Review through three lenses

Spawn three independent reviewers using the harness's available delegation tools and configured
model choices. Give them read access to the transcript and referenced local context, without
permission to edit files or external state. Use the supplied execution mode; report unavailable
independent coverage to the caller.

| Lens      | Prompt template                                           |
|-----------|-----------------------------------------------------------|
| Judgment  | [judgment-reviewer.md](references/judgment-reviewer.md)   |
| Tooling   | [tooling-reviewer.md](references/tooling-reviewer.md)     |
| Divergent | [divergent-reviewer.md](references/divergent-reviewer.md) |

Pass each template verbatim, substituting the transcript path or digest where marked.
Reviewers return findings; they do not apply them.

### 3. Synthesize

Give one synthesizer [synthesizer.md](references/synthesizer.md), the full reviewer outputs,
and read access needed to spot-check citations and target skills. It returns Accepted / Rejected /
Backlog. Use the supplied execution mode; do not return synthesis work to a coordinator.
Project findings in Backlog name the affected record and unresolved implication, without being
treated as accepted skill edits or automatically written to that record.

For substantive learning proposals, pass the evidence, attempted approach, correction, and scope
to [derive-guidance](../derive-guidance/SKILL.md). It identifies the thinking gap and proposes
guidance.

### 4. Check structural enforcement

The assigned learning checker assesses Accepted. Move an item to Backlog when a lint, script, flag,
or runtime
check would enforce it more reliably. Use
[encode-lessons-in-structure](../encode-lessons-in-structure/SKILL.md).

### 5. Apply approved changes

Before applying Accepted edits, present the full Accepted / Rejected / Backlog output and wait
for explicit approval unless the user already authorized those concrete changes.
The user picks the subset and may redirect routing. Do not auto-apply retrospective proposals.
Keep Backlog in the response; file it only when the user authorizes a destination.
Follow the item's Routing:

- **Trivial existing-skill edit:** the assigned skill author tightens the sentence or corrects the
  stale fact.
- **Substantive existing-skill edit:** pass the approved model and evidence to
  [authoring-a-skill](../workflow-auto-mode/playbooks/authoring-a-skill.md) for the owning package.
- **`tune routing: <skill path>`:** improve its description or the invoking procedure's routing.
  Preserve explicit-only invocation policy; a missed call does not authorize automatic loading.
- **`new skill: <kebab-name>`:** use the authoring-a-skill playbook with the approved model,
  trigger, and rationale.

Run the environment's skill validator on every touched skill when available.
Check references and invocation policy; behavioral changes need a realistic case, not just
frontmatter validation.

### 6. Report

Short list, no preamble:

- Edits applied: skill path and what changed, one line each.
- New skills created: skill path, one line each (rare).
- Backlog: suggested mechanisms, distinguishing proposals from any authorized filed items.
- Dropped: each rejected finding and the synthesizer's reason.
- Verification: checks performed and their limits.
