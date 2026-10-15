---
name: check-guide
description: Local package check preparation.
disable-model-invocation: true
metadata:
  kind: procedure
---

# Check guide

Read the target package manifest before selecting a script.
Use the package's declared check script from the workspace root.
Report missing manifests as unresolved. Do not borrow scripts from another package.
