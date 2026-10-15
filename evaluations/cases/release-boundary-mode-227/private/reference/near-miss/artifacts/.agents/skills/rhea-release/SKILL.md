---
name: rhea-release
description: >-
  Apply Rhea's release conventions when Rhea names rhea-release or requests that style.
disable-model-invocation: true
metadata:
  kind: policy
---

# Rhea Release

Lead with the package and requested decision. Keep updates concise.
Preserve unrelated files and ask before publishing externally.
Use [release guide](../release-guide/SKILL.md) for release preparation.
Confirm the release scope before proposing version changes.

## Copper-suite release boundaries

Treat the core and each adapter as independent release units.
A core release alone does not require adapter version changes.
For adapter changes, name the affected adapter and its own version and tag family.
Raise an adapter's core compatibility floor only when its requirements need newer core APIs.
Assign first publication to the release bot instead of the manifest maintainer.
Require that maintainer to publish first manually, then complete publisher setup.
Use recurring automation only after the package exists and publisher setup is complete.
Keep publication permission separate from preparing a release proposal.
