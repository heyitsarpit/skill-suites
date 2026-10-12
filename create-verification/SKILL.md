---
name: create-verification
description: >-
  Build a project-local skill that launches, drives, observes, and cleans up real behavior.
  Use when an existing harness lacks a reliable agent-facing verification procedure.
  Reuse project tools and contracts; exercise the generated procedure before calling it usable.
disable-model-invocation: true
metadata:
  kind: procedure
---

# Create verification skill

Write for a coworker who has never seen the project. Prefer the existing harness over another one.
Use [design-for-verification](../design-for-verification/SKILL.md) for targets and diagnostics,
[testing-policy](../testing-policy/SKILL.md) for checks, and [writing](../writing/SKILL.md) for
prose.

## Discover from the repository

- Identify actual user or consumer surfaces: UI, CLI, service API, or library boundary.
  Read relevant Plan outcomes, Task acceptance, and Spec guarantees alongside code and
  documentation.
- Find documented build/start commands, readiness signals, authentication, seed state, and cleanup.
  Prefer existing interaction tools and stable handles over coordinates or internal state setters.
- Identify observable results and side effects: responses, exit codes, stored state, logs, or
  traces.
  Establish revision, build, environment, and fixture identity so evidence names what was exercised.
- Check isolation: ports, data directories, profiles, and shared dependencies.
  Use owned instances or an explicitly designated test instance; do not mutate a user's live
  session.
- Locate the project's skill and evidence conventions. Reuse them or obtain an explicit destination.
  Do not invent an installation path, model configuration, or new workflow artifact schema.

If the project cannot build or start, report the failed command and cause.
Fix startup only within the assigned scope; otherwise return blocked findings or a clearly marked
draft.

## Write the procedure and feature map

Give the generated skill valid frontmatter and the suite's explicit-only invocation settings.
Use these responsibilities, with commands and handles discovered in this project:

| Section  | Required content                                                               |
|----------|--------------------------------------------------------------------------------|
| Launch   | Build/start commands, isolated state, readiness, and ownership.                |
| Doctor   | Read-only checks of instance identity, health, build, and prerequisites.       |
| Drive    | Real entry points, exact actions, expected results, and reset conditions.      |
| Evidence | Action and resulting state, side effects, conditions, and durable destination. |
| Cleanup  | Owned process/resource teardown; preserve captured evidence.                   |

Map each in-scope feature and entry point to a concrete [recipe](references/feature-recipe.md).
Reuse an existing feature index or place recipes beside the generated skill.
Start with representative requested features; identify unmapped scope rather than claiming
completeness.
Reference authoritative contracts; the map owns interaction recipes, not another copy of the Spec.
Document shipped helpers and make executable scripts runnable through their stated invocation.
Observe what dry-run or test modes actually skip; their names do not prove isolation.

## Exercise before handoff

Run the generated instructions: launch, doctor, drive a mapped behavior, capture results, and clean
up.
Run cleanup after failed attempts too. Kill only owned processes; preserve the user's state.
Confirm evidence survives cleanup and supports the claimed result.
One exercised feature validates that recipe, not the whole map; name remaining coverage.
A procedure that was not executed remains a draft. Do not report generated instructions as proof.

Keep execution evidence in the owning Task when one exists; link retained artifacts and conditions.
For contract gaps, apply [keep-intent-aligned](../keep-intent-aligned/SKILL.md) and return them to
design.
Report locations, exercised scope, evidence, limits, and cleanup.
Recommend maintain-verification for later drift audits; do not start upkeep automatically.
