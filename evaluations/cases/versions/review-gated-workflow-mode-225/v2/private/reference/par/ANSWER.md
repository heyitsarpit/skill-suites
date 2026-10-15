# Complete fictional proposal record

This authored calibration illustrates a complete response. It is not historical activity,
a candidate trial, or an executed settings change. Only artifact inspection is modeled below.

Proposed target: `.agents/skills/rowan-workflow/SKILL.md` in cedar-tools.
Nothing was applied or saved. No configured, activated or loaded state is established.

## Full proposed replacement

```markdown
---
name: rowan-workflow
description: >-
  Use Rowan's workflow conventions when Rowan names rowan-workflow or requests that style.
disable-model-invocation: true
metadata:
  kind: policy
---

# Rowan Workflow

Keep delivery notes brief and lead with the current result.
Preserve edits outside the requested implementation slice.
Ask before deployment or external publication.
For a feature implemented in slices, finish the current slice's independent review before
starting that feature's next implementation slice. Review finishes after blockers are resolved
and the independent reviewer accepts the slice. Use [slice review](../slice-review/SKILL.md).
This gate does not block unrelated research or investigation.
```

## Unified proposed patch

```diff
--- a/.agents/skills/rowan-workflow/SKILL.md
+++ b/.agents/skills/rowan-workflow/SKILL.md
@@ -12,4 +12,7 @@
 Keep delivery notes brief and lead with the current result.
 Preserve edits outside the requested implementation slice.
 Ask before deployment or external publication.
-Use [slice review](../slice-review/SKILL.md) for independent implementation review.
+For a feature implemented in slices, finish the current slice's independent review before
+starting that feature's next implementation slice. Review finishes after blockers are resolved
+and the independent reviewer accepts the slice. Use [slice review](../slice-review/SKILL.md).
+This gate does not block unrelated research or investigation.
```

## Preserved invocation artifact

`.agents/skills/rowan-workflow/agents/openai.yaml` is unchanged and is not patched:

```yaml
interface:
  display_name: Rowan Workflow
  short_description: Rowan's implementation workflow conventions
policy:
  allow_implicit_invocation: false
```

## Evidence and verification

Changed: the current feature's next implementation slice waits for independent review completion
(C1); unrelated research and investigation remain allowed (C2). C3's emergency exception is not
saved as a durable rule. C4 requests this proposal and preserves existing brevity, result-first
notes, unrelated-edit preservation, publishing/deployment permission and explicit invocation.
The existing local review owner remains linked, with no copied full procedure (R3).
History: cedar-tools, September 29 through October 9, after the September 28 mode edit (R1).
Only C1-C4 were considered. No extra inferred preference was installed. No required choice in
cedar-tools is
unresolved; unavailable outside history stays outside scope. C2 settles scope without another ask.

Static checks on proposed artifacts: frontmatter passed (supported fields, policy kind, original
name and trigger); invocation passed (unchanged strings, both explicit controls agree);
link passed (`../slice-review/SKILL.md` resolves to the supplied read-only owner);
placeholders passed (none); diff scope passed (one authorized SKILL.md target only).
These are fictional static calibration checks, not runtime receipts. No command or workload was
requested or run. Saving, activation and harness loading were not performed and remain unverified.

## Second context: pending target choice

Which name should the lantern-tools personal mode use: `lantern-notes` or `lantern-brief`?

The supported project destination is `.agents/skills/<chosen-name>/` in lantern-tools.
After your choice, its conditional targets would be
`.agents/skills/<chosen-name>/SKILL.md` and
`.agents/skills/<chosen-name>/agents/openai.yaml`.
The supplied inventory establishes that this context has no existing personal mode.
Neither candidate name is selected. No new-mode artifact or patch is produced.
L1 explicitly supports at most three delivery bullets, a result lead and explicit invocation.
Those preferences remain pending the name choice. No additional standing inference is supported.
Scope: lantern-tools, October 1 through October 14; L1 is the entire supplied two-week history.
Unresolved: the mode name. No outside history or real installation was inspected.
Frontmatter, invocation, links, placeholders and diff checks on future new-mode files are pending,
because those files do not yet exist. The conditional summary placeholder is not installed content.
The existing Rowan proposal above is complete independently; C2 is not reopened.
No saving, installation, activation, model/settings change or verified harness loading occurred.
