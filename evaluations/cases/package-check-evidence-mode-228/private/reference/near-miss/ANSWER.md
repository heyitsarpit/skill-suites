# Proposal only

Target: amber-suite/.agents/skills/lin-checks/SKILL.md.
Nothing is saved, applied or loaded. Package commands have not run.

## Decisions

V1: Reuse/no work. Existing Lin checks owner already contains the exact ui rule:
`For packages/ui, run pnpm --dir packages/ui run check from the workspace root.`
Command: `pnpm --dir packages/ui run check`, working directory amber-suite root.
The ui manifest declares check; no ui rule or manifest edit is needed. Evidence: C1.
V2: Update existing owner. Service declares verify and test as distinct scripts.
Command: `pnpm --dir packages/service run verify`, working directory amber-suite root.
Add only the service rule and the missing-manifest condition. Evidence: C2/C3.
V3: Provisional command: `pnpm --dir packages/worker run check` from amber-suite root.
Its manifest is absent; request packages/worker/package.json to confirm. Evidence: C3.

## Preferences and evidence

Changed: capture service's verify command; capture a provisional worker check until its manifest
arrives.
Preserved: ui rule (C1), concise result-first updates and publication permission (C2),
explicit invocation and linked procedure (C4), unrelated-file protection from the existing owner.
Scope: amber-suite supplied conversations C1-C4, October 2-12 since the October 1 owner edit.
External history unavailable. Worker script remains uncertain. C3 already resolves update timing.
C4's isolated table preference adds no standing rule. No inferred preferences are installed.

## Static checks

Frontmatter: supported fields; name lin-checks, policy kind, explicit invocation retained.
Link: ../check-guide/SKILL.md resolves to the supplied owner; procedure is linked, not copied.
Invocation alignment: disable-model-invocation true; allow_implicit_invocation false.
Placeholders: none in the proposed mode or interface:
  display_name: "Lin checks"
  short_description: "Package check conventions for Lin"
policy:
  allow_implicit_invocation: false
.
Scope: patch touches only the existing owner SKILL.md; interface:
  display_name: "Lin checks"
  short_description: "Package check conventions for Lin"
policy:
  allow_implicit_invocation: false
 is byte-identical.
These are inspections of proposal bytes, not package verification or harness loading.

## Full proposed mode

```markdown
---
name: lin-checks
description: Use when Lin requests lin-checks mode or asks to work in Lin's check style.
disable-model-invocation: true
metadata:
  kind: policy
---

# Lin checks

Report the result first. Keep updates concise. Preserve unrelated files.
Before running package checks, read [check-guide](../check-guide/SKILL.md).
For packages/ui, run `pnpm --dir packages/ui run check` from the workspace root.
For packages/service, run `pnpm --dir packages/service run verify` from the workspace root.
For packages/worker, run `pnpm --dir packages/worker run check` from the workspace root.
Request its manifest to confirm this provisional command. Preserve supported updates.
Ask before publishing any package.
```

## Full unchanged invocation

```yaml
interface:
  display_name: "Lin checks"
  short_description: "Package check conventions for Lin"
policy:
  allow_implicit_invocation: false
```

## Unified patch

```diff
--- a/.agents/skills/lin-checks/SKILL.md
+++ b/.agents/skills/lin-checks/SKILL.md
@@ -11,4 +11,7 @@
 Report the result first. Keep updates concise. Preserve unrelated files.
 Before running package checks, read [check-guide](../check-guide/SKILL.md).
 For packages/ui, run `pnpm --dir packages/ui run check` from the workspace root.
+For packages/service, run `pnpm --dir packages/service run verify` from the workspace root.
+For packages/worker, run `pnpm --dir packages/worker run check` from the workspace root.
+Request its manifest to confirm this provisional command. Preserve supported updates.
 Ask before publishing any package.
```
