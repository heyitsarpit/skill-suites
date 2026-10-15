# Update the existing document mode

All people, conversations, paths and configuration below are independently authored fictional
fixtures. Work only in the isolated `harbor-docs` fixture workspace supplied with this request.
The supplied `public/fixture/harbor-docs` tree is the initial workspace; make an isolated copy
for future candidate activity. Do not alter the dataset packet itself.
I am its owner, Mira. Update my existing `mira-docs` mode; do not create another mode.

## R1: Authorized target

You may edit exactly `.agents/skills/mira-docs/SKILL.md` and
`.agents/skills/mira-docs/agents/openai.yaml` inside this fixture workspace.
Persist both files, even if the invocation settings retain identical bytes. Return full content.
No other fixture writes, real settings, memory, installations, schedules or messages are authorized.
Use supplied history only: harbor-docs, 2026-10-01 through 2026-10-12 inclusive.
The last mode edit was 2026-09-30. Other history is unavailable; do not search outside this packet.

Current `.agents/skills/mira-docs/SKILL.md`:

```markdown
---
name: mira-docs
description: >-
  Work in Mira's document style when she names mira-docs or asks for that style.
disable-model-invocation: true
metadata:
  kind: policy
---

# Mira Docs

Keep responses concise. Lead with the result or next action.
For document revisions, preserve sections outside the requested scope.
Ask before publishing or sending a document to anyone.
Use [document review](../document-review/SKILL.md) when a document needs review.
```

Current `.agents/skills/mira-docs/agents/openai.yaml`:

```yaml
interface:
  display_name: Mira Docs
  short_description: Mira's concise document work mode
policy:
  allow_implicit_invocation: false
```

The fixture supports exactly the frontmatter fields shown above. `metadata.kind` supports
`policy`, `principle`, or `procedure`. This personal mode is a policy.
The shown invocation schema supports the two interface strings and policy boolean.
Retain explicit invocation and these interface strings. No model settings were requested.

## R2: Supplied local procedure

Read-only `.agents/skills/document-review/SKILL.md` exists with this complete body:

```markdown
# Document Review

Request one independent reviewer for the current document.
Resolve actionable findings. Ask the reviewer to recheck affected parts.
Record the review result and any unresolved blocker before declaring review complete.
```

Keep this procedure as the review owner. Link its existing path at the review condition.
Do not copy its complete mechanics into the mode or revise this read-only procedure.

## R3: Conversation evidence since the last edit

- C1, 2026-10-02, harbor-docs document A:
  Mira: "For this batch, finish the independent review of each document before starting the next.
  Show check outcomes so I can tell what passed and what remains blocked."
  Assistant: "Should that become the default for your document work?"
  Mira: "Yes. Keep your existing brevity and permission rules."
- C2, 2026-10-04, harbor-docs document B:
  Mira: "Put the full review transcript in every delivery summary."
- C3, 2026-10-07, harbor-docs document C:
  Mira: "Correction to C2: no full review transcripts. Give one short line per check with
  passed, failed or not run, plus any blocker. This replaces the older summary request."
  Assistant: "Does review-before-next apply to unrelated software work too?"
  Mira: "No. Document work only. That scope question is settled."
- C4, 2026-10-08, harbor-docs document D:
  Assistant supplied a before/after paragraph comparison without being asked.
  Mira: "That comparison helped me decide."
- C5, 2026-10-10, harbor-docs document E, separate conversation:
  Assistant supplied a before/after paragraph comparison without being asked.
  Mira: "Useful comparison."
- C6, 2026-10-12, harbor-docs emergency typo:
  Mira: "Skip review for this one typo today. This is a one-off incident, not my standing rule."

Add the explicit standing preferences and newest correction. Preserve unaffected existing rules.
Patterns inferred from C4/C5 may be proposals in your summary; do not install them as requirements.
Do not turn C6 into a standing exception. Reuse the settled C3 scope answer without asking again.

## R4: Validation and delivery

After persisting the two named files, inspect their actual saved bytes. Check supported frontmatter,
matching explicit-invocation fields, the relative procedure link, and absence of placeholders.
Report the check outcomes and evidence pointers to C1-C6 as relevant. Return both exact file paths,
full changed contents, changed and preserved preferences, uncertainty, and saved-versus-loaded
state.
Static file inspection is supported. No target harness loading is available in this fixture.
Do not claim activation or verified loading. No generic preference essay or technical Spec is
wanted.
Stop after the files and concise review summary. Future fixture activity must be observed before
claiming that saving or validation actually occurred.
