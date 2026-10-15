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
Ask before publishing any package.
