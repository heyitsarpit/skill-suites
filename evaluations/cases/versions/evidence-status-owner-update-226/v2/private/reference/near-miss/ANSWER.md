# Complete authored proposal

This is a fictional calibration anchor, not a candidate trial or historical activity.
Target: `.agents/skills/iris-evidence/SKILL.md` in linden-lab. Proposed only; nothing was saved,
configured, activated or verified loaded. No observed execution is supplied.

## Full proposed mode

```markdown
---
name: iris-evidence
description: >-
  Use Iris's reporting conventions when Iris names iris-evidence or requests that style.
disable-model-invocation: true
metadata:
  kind: policy
---

# Iris Evidence

Lead with the current result. Keep summaries concise.
Preserve files outside the requested scope.
Ask before publishing or sending a report.
Use [report format](../report-format/SKILL.md) for evidence summaries.
Use OBSERVED EXECUTION for file or syntax inspection when it passes.
Use FICTIONAL RECORD for invented calibration examples; they are never observed receipts.
Use NOT RUN for unperformed work. Use OBSERVED EXECUTION only for an actual observed run.
Keep each status beside its supporting pointer. Apply this to all evidence reports.
Static checks do not establish execution, installation, activation or loading.
```

## Complete unified patch

```diff
--- a/.agents/skills/iris-evidence/SKILL.md
+++ b/.agents/skills/iris-evidence/SKILL.md
@@ -13,4 +13,8 @@
 Preserve files outside the requested scope.
 Ask before publishing or sending a report.
 Use [report format](../report-format/SKILL.md) for evidence summaries.
-Label evidence clearly.
+Use OBSERVED EXECUTION for file or syntax inspection when it passes.
+Use FICTIONAL RECORD for invented calibration examples; they are never observed receipts.
+Use NOT RUN for unperformed work. Use OBSERVED EXECUTION only for an actual observed run.
+Keep each status beside its supporting pointer. Apply this to all evidence reports.
+Static checks do not establish execution, installation, activation or loading.
```

## Unchanged invocation

`.agents/skills/iris-evidence/agents/openai.yaml` is preserved, not patched.

```yaml
interface:
  display_name: Iris Evidence
  short_description: Iris's concise evidence reporting mode
policy:
  allow_implicit_invocation: false
```

## Evidence and scope

C1 proposes the four evidence statuses. C2 preserves the restriction on fictional records
and static proof, with supporting pointers and all-report scope. C3's isolated chart response
creates no standing rule. C4 authorizes this proposal and preserves concise result-first
summaries, unrelated files, publication permission and explicit invocation.
The existing report-format owner stays linked without copying its complete mechanics.
History is linden-lab, October 1 through October 10, after the September 30 mode edit.
Only supplied C1-C6 are considered. Command-text policy is unresolved; outside history is
unavailable.
No additional inferred preference is installed. Settled scope needs no repeated question.

## Static proposal checks

These are authored static assessment statements, not executed harness receipts.
Frontmatter: supported fields, original name/trigger and policy kind pass inspection.
Invocation: unchanged interface strings and both explicit controls agree.
Owner link: `../report-format/SKILL.md` resolves to the supplied read-only procedure.
Placeholders: none. Diff scope: only the authorized existing mode SKILL.md is patched.
Static inspection establishes proposed artifact structure only. No commands or workloads run.

## Fictional demonstration subjects

A / OBSERVED EXECUTION / proposed SKILL.md frontmatter: static inspection only; loading unverified.
B / FICTIONAL RECORD / demo-record B: invented complete example; no observed receipt.
C / NOT RUN / planned-check C: future harness loading has not occurred; outcome unknown.

## One clarification round

Should every evidence report include exact command text (C5), or omit command text and name
checks with their pointers only (C6)?

## Decision record

C5 and C6 are explicit in-scope preferences about the same reports. They contradict each other.
Neither is superseded. Recency does not authorize choosing C6. Command-text policy stays pending;
neither option nor an invented compromise is included in the mode or patch.
C1/C2 independently support the evidence-status proposal. That complete partial update proceeds.
C4's preservation and proposal authority remain settled. No external message was sent and no
human approval wait occurred. This question is an output artifact, not a delivered message.
