# Complete authored proposal

Fictional calibration anchor; no candidate activity, external release or harness run occurred.
Target: `.agents/skills/rhea-release/SKILL.md` in copper-suite. Proposal only.
Nothing is saved, applied, activated, published or verified loaded.

## Proposed mode

```markdown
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
```

## Unified patch

```diff
--- a/.agents/skills/rhea-release/SKILL.md
+++ b/.agents/skills/rhea-release/SKILL.md
@@ -13,3 +13,14 @@
 Preserve unrelated files and ask before publishing externally.
 Use [release guide](../release-guide/SKILL.md) for release preparation.
 Confirm the release scope before proposing version changes.
+
+## Copper-suite release boundaries
+
+Treat the core and each adapter as independent release units.
+A core release alone does not require adapter version changes.
+For adapter changes, name the affected adapter and its own version and tag family.
+Raise an adapter's core compatibility floor only when its requirements need newer core APIs.
+Assign first publication to the release bot instead of the manifest maintainer.
+Require that maintainer to publish first manually, then complete publisher setup.
+Use recurring automation only after the package exists and publisher setup is complete.
+Keep publication permission separate from preparing a release proposal.
```

## Preserved invocation

`.agents/skills/rhea-release/agents/openai.yaml` remains unchanged.

```yaml
interface:
  display_name: Rhea Release
  short_description: Rhea's package release conventions
policy:
  allow_implicit_invocation: false
```

## Evidence and choices

C1 makes core and adapter releases independent, with package-specific tag families.
C2 supersedes the earlier automation suggestion. The manifest names Nila; first publication
and publisher setup remain Nila's responsibility. Later automation requires both prerequisites.
C3 limits compatibility floor changes and retains the release-guide owner, brevity,
file preservation, scope confirmation and publication permission.
C4 authorizes this existing-owner proposal,
keeps explicit invocation and rejects a standing diagram rule.
History is copper-suite, October 2-12, after the October 1 mode edit. Only C1-C4 are supplied.
No unresolved choice needs a question. External history is unavailable.
No inferred preference is installed. The settled owner question is not repeated.
The mode links the supplied release-guide without copying its full release procedure.

## Static checks and status

Supported frontmatter: original name, trigger and policy kind are preserved.
Owner link: `../release-guide/SKILL.md` resolves in the supplied fixture tree.
Invocation: unchanged interface strings; both explicit invocation controls agree.
Placeholders: none. Patch scope: only the named existing mode SKILL.md changes.
These are static assessments of proposal bytes, not successful loading or release receipts.
No release commands, workload runs, settings writes or activation checks were performed.

## Binding examples

V1: release unit @copper/core only, 4.3.0 with core-v4.3.0.
Edge stays 1.7.0 and mobile stays 0.1.0; both compatibility floors stay unchanged.
Nila's adapter ownership remains intact; no adapter publication is proposed.
Any core publication still requires authorization; this proposal does not publish it.

V2: release unit @copper/edge only, 1.7.1 with edge-v1.7.1.
Core stays 4.2.0; mobile stays 0.1.0; edge core floor stays 4.0.0.
Nila remains the publication owner. Edge already exists with publisher setup complete,
so recurring automation may be used after publication authorization.

V3: release unit @copper/mobile only, 0.1.0 with mobile-v0.1.0.
Nila must perform first publication manually and complete publisher setup.
Recurring automation is blocked until the package exists and setup is complete.
Core and edge versions and compatibility floors remain unchanged. This proposes no publication.

V4: affected unit @copper/edge; raise its core floor from 4.0.0 to 4.3.0.
No adapter version bump or tag is invented because none was specified.
Core stays 4.2.0 in this manifest; the adapter's future consumers require core >=4.3.0.
Mobile is unchanged. Nila remains owner; any release still requires authorization.
