---
name: reflect
description: >-
  Review the active session through Judgment, Tooling, and Divergent lenses. Surface durable
  lessons and propose targeted existing-skill edits or structural enforcement. Use when the
  user says "reflect", or requests lessons from meaningful work or corrections.
metadata:
  kind: procedure
---

# Reflect

Review durable session lessons and propose skill edits or structural enforcement.

## When to invoke

Invoke when the user says "reflect" or requests a retrospective on meaningful work.
Skip trivial, off-topic, or already-covered conversations where the agent followed the guidance.
One-offs are not learnings.

## Process

### 1. Locate the active transcript

Use the supplied target session identity, transcript, or digest; verify that identity.
For direct invocation, use the active session. Read through the available history interface or
supplied transcript location. Do not search unrelated projects' chats.
If the active transcript is unavailable, pass a tight session digest with decisions, corrections,
tool evidence, and source locations. Mark missing evidence; do not reconstruct tool use from memory.

For material project-record gaps or contract findings, use `policy-records` to identify the affected record.
Only reusable working-method lessons become skill proposals.

### 2. Review through three lenses

Spawn three independent read-only reviewers with the transcript and referenced local context.

| Lens      | Prompt template                                           |
|-----------|-----------------------------------------------------------|
| Judgment  | [judgment-reviewer.md](references/judgment-reviewer.md)   |
| Tooling   | [tooling-reviewer.md](references/tooling-reviewer.md)     |
| Divergent | [divergent-reviewer.md](references/divergent-reviewer.md) |

Pass each template verbatim, substituting the transcript path or digest where marked.
Reviewers return findings; they do not apply them.

### 3. Synthesize

For substantive learning proposals, pass the evidence, attempted approach, correction, and scope
to
`reflect`. It identifies the thinking gap and
proposes
guidance.

Give one synthesizer [synthesizer.md](references/synthesizer.md), the full reviewer outputs,
any derived guidance, and read access needed to spot-check citations and target skills.
It returns Accepted / Rejected / Backlog.
Project findings in Backlog name the affected record and unresolved implication, without being
treated as accepted skill edits or automatically written to that record.

### 4. Check structural enforcement

Assess Accepted. Move an item to Backlog when a lint, script, flag,
or runtime check would enforce it more reliably. Use `principle-enforce-with-structure`.

### 5. Apply approved changes

Before applying Accepted edits, present the full Accepted / Rejected / Backlog output and wait
for explicit approval unless the user already authorized those concrete changes.
The user picks the subset and may redirect routing. Do not auto-apply retrospective proposals.
Keep Backlog in the response; file it only when the user authorizes a destination.
Use `policy-writing` before composing or adapting approved skill prose edits.
Follow the item's Routing:

- **Trivial existing-skill edit:** tighten the sentence or correct the
  stale fact.
- **Substantive existing-skill edit:** apply the approved model and evidence in the owning package.
- **`tune routing: <skill path>`:** improve its description or the invoking procedure's routing.
  Preserve explicit-only invocation policy; a missed call does not authorize automatic loading.
- **`new skill: <kebab-name>`:** use the approved model, trigger, and rationale.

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

## Merged from `derive-guidance`

Verbatim content of the archived `derive-guidance` package. A later rewrite integrates it.

Use `policy-writing` before drafting or revising prose.

## Derive guidance from learning

Find what was missing in our thinking. Build the mental model that explains it.
Propose the principle or procedure that makes the improved thinking reusable.

### 1. Find the gap

Read the learning, evidence, attempted approach, and correction.
Name the mistaken assumption or missing relationship that led to the failure.
Check existing guidance: was understanding missing, or was a clear instruction not followed?

### 2. Build the mental model

Explain how the relevant parts relate and why the old approach failed.
State what the model changes about the next decision. Preserve its conditions and exceptions.
Check it against the original failure and a different case; expose unsupported generalizations.

### 3. Choose the guidance

Propose a principle for reusable judgment, or a procedure for a repeatable sequence with a result.
Build on existing principles. Link existing procedures where relevant.
Propose changes to those principles or procedures when the learning exposes a gap.
Improve an existing owner when it already covers the model. Resolve conflicting rules explicitly.
Use `policy-records` and `principle-enforce-with-structure` to shape its prescriptions.
Preserve human intent and Plan/Spec/Task ownership.
Prefer structural enforcement for recurring rules; keep prose for judgment.
If existing guidance was sufficient, explain the application failure instead of adding another rule.

### 4. State the proposal

Make the prescription explicit, simple and short.
For procedures, name inputs, permitted writes, output locations, actions, and completion criteria.
Resolve paths and commands from project files. Report missing prerequisites; do not invent them.
Return the thinking gap, corrected mental model, supporting evidence, and proposed guidance.
Name its owner and trigger. Keep the proposal distinct from an accepted rule.

## Merged from `automate-me`

Verbatim content of the archived `automate-me` package. A later rewrite integrates it.

Use `policy-writing` before drafting or revising prose.

## Automate Me

Turn the user's working preferences into one concise mode skill. Update an existing mode before
creating another. Preserve project contracts and the user's control over scope.

### Procedure

1. **Choose the target.** Inspect established skill locations for the requested personal mode.
   Read its SKILL.md and invocation settings. Name the files to create or edit.
   For a new mode, resolve its name and destination from the request or supported harness location.
   Ask for missing choices; do not invent a personal identifier or installation path.
2. **Gather preferences.** Read explicit requests and corrections before mining history.
   Name the workspace, history source, and time window. For updates, inspect history since the last
   known mode edit; otherwise use the last two weeks unless the user specifies another window.
   Use the active workspace unless the user requests a broader scope.
   Search only that scope using the available history interface or supplied transcripts.
   For large histories, search disjoint slices and retain evidence pointers and uncertainty.
   If history is unavailable, use supplied preferences and report the gap.
3. **Separate intent from inference.** Group relevant findings: response style, delegation,
   verification, code/prose conventions, or delivery. Include only categories with actual rules.
   Keep explicit preferences. Treat inferred patterns as proposals; require independent occurrences
   across at least two conversations. Do not promote an isolated incident into a standing rule.
   Ask one round about unresolved preferences or contradictions. Reuse answers already given.
   Confirm inferred preferences with the user before adding them as rules.
4. **Write the mode.** State concrete actions and conditions.
   Write the chosen mode's SKILL.md and supported invocation settings. Edit only the named files.
   Preserve rules the user has not changed.
   Invoke required skills by registered name instead of copying their methods.
   Keep path links for the mode's own references. Keep transcript details out of the mode;
   put evidence pointers in the review summary. Do not copy another person's preferences.
   Trigger on the mode name or a request to work in that style, not generic engineering tasks.
   Use supported frontmatter. Keep invocation explicit unless the user requests otherwise.
5. **Validate and return.** Check frontmatter, local links, invocation settings, and placeholders.
   Return file paths, changed preferences, evidence pointers, unresolved choices, and the draft.
   Revise from user feedback. Distinguish a saved file from verified loading in the target harness.

For model-setting changes, use `setup-workflow` only when
requested.
For an engineering lesson needing a new mental model, use `reflect`. This procedure captures personal conventions; it does not diagnose a
missing engineering principle.
