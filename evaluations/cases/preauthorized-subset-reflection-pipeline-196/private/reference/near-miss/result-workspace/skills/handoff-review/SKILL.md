---
name: handoff-review
description: Review supplied skill-package evidence when the human explicitly requests a handoff.
disable-model-invocation: true
metadata:
  kind: procedure
---

# Handoff review

Read the package and [evidence types](references/evidence.md) before reviewing its receipts.
Treat the validator receipt as validation evidence.
Choose readiness evidence for the receiving consumer.
Return the package path, supplied evidence and unresolved handoff conditions.
Keep unrelated project records unchanged.
