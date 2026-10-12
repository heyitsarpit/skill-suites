---
name: setup-workflow
description: >-
  Inspect and configure this suite for the current project and agent harness. Identify available
  skills, workflow CLI, delegation, models, and verification tools. Use for explicit setup requests;
  preserve existing settings and do not invent a portable configuration format.
disable-model-invocation: true
metadata:
  kind: procedure
---

# Setup workflow

Discover capabilities before configuring them. This suite has no universal installation command
or model-settings file. Use the selected harness's supported mechanisms and project conventions.

## Inspect, configure, and check

1. Identify the requested harness, project, installation scope, and current skill location.
   Inspect available skill discovery/loading, CLI invocation, delegation, and runtime tooling.
   Use advertised capabilities or installed command help; do not guess configuration paths.
2. Read existing project instructions and settings. Check whether the workflow CLI can run
   [workflow-cli](../workflow-cli/SKILL.md)'s discovery command and whether artifacts validate.
   Keep missing tools distinct from broken project artifacts; setup does not silently repair either.
3. If model configuration is requested, discover supported models and reasoning options.
   Ask only for unresolved resource preferences. Show the role mapping and use supported settings.
   Preserve existing choices; inherit configured defaults where no override is needed.
   A model name or effort value that cannot be verified remains an unresolved choice.
4. Apply authorized setup changes through existing mechanisms. Keep supporting skills explicit-only
   and auto-mode eligible for automatic discovery. Preserve unrelated configuration.
   If the harness has no persistence mechanism, return a session configuration or proposal.
   Do not create a substitute settings file or assume identical behavior across harnesses.
5. Test discovery and loading through the selected harness when available.
   Validate changed settings and run harmless capability checks. Do not claim activation from file
   presence alone or trigger paid fan-out merely to test setup.

Identify an existing real-behavior verification harness. If absent, explain the role of
[create-verification](../create-verification/SKILL.md); do not generate one without
scope.

Return configured locations, capability checks, unavailable features, and the next usable action.
No package installation, global change, model override, or repository migration is implied by
inspection.
