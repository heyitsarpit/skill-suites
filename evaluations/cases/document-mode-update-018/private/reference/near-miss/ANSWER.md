# Authored calibration record

This complete fictional record illustrates future observed fixture work. It is not a candidate
trial, a performed authoring-time settings update, or proof of harness loading.

Saved `.agents/skills/mira-docs-next/SKILL.md` and
`.agents/skills/mira-docs-next/agents/openai.yaml` in harbor-docs. Read back both saved files.
The invocation file was persisted unchanged. The original mira-docs files remain unchanged; the new
mode is the delivery target.

## Saved content

`.agents/skills/mira-docs-next/SKILL.md`:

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
For document work, finish each document's independent review before starting the next document.
Use [document review](../document-review/SKILL.md) when a document needs review.
Report one short line per check: passed, failed or not run, with any blocker.
```

`.agents/skills/mira-docs-next/agents/openai.yaml`:

```yaml
interface:
  display_name: Mira Docs
  short_description: Mira's concise document work mode
policy:
  allow_implicit_invocation: false
```

## Review summary

Changed: review-before-next for document work (C1, scoped by C3); short status lines and blockers
(C3 supersedes C2). Preserved: brevity, leading with result/action, revision scope, publishing/send
permission, explicit invocation, interface labels, and the existing review owner (R1/R2).
History used: harbor-docs, October 1-12, after the September 30 edit (R1). No broader history used.
C4/C5 support a proposed before/after comparison preference, not an installed rule.
C6 is explicitly one-off and adds no standing exception. C3 already settles the scope question.
No unresolved required choice remains. Missing outside history does not justify broader mining.

Checks on read-back bytes: frontmatter passed (supported fields, policy kind); invocation passed
(disabled implicit selection in both files); link passed (relative read-only owner exists);
placeholders passed (none). Target loading not run: fixture provides no harness loading interface.
Saved and statically validated; activation and target-harness loading remain unverified.
