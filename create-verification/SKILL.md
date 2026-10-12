---
name: create-verification
description: >-
  Build a project-local skill that launches, drives, observes, and cleans up real behavior.
  Create and exercise a missing verifier, or audit an existing one when requested or when
  source changes or failed runs indicate stale recipes. Reuse project tools and contracts.
disable-model-invocation: true
metadata:
  kind: procedure
---

# Create verification skill

Create and exercise a verifier when none exists. Audit an existing verifier when its coverage or
instructions need checking. Reuse the project's harness and write exact launch, drive, observation,
and cleanup instructions that a fresh coworker can execute.

## Choose the operation

For an existing verifier, load the [audit checklist](references/audit.md) when the user requests an
audit, relevant product changes invalidate recipes, or failures indicate stale instructions.
Declare the audit scope before running it. Ordinary feature checks do not trigger a whole-map audit.
For a missing verifier, follow the creation steps below.

Use [design-for-verification](../design-for-verification/SKILL.md) for targets and diagnostics,
[testing-policy](../testing-policy/SKILL.md) for checks, and [writing](../writing/SKILL.md) for
prose.

## 1. Discover from the repository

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

## 2. Write the procedure and feature map

Give the generated skill valid frontmatter and the suite's explicit-only invocation settings.
Use these responsibilities, with commands and handles discovered in this project:

| Section  | Required content                                                               |
|----------|--------------------------------------------------------------------------------|
| Launch   | Build/start commands, isolated state, readiness, and ownership.                |
| Doctor   | Read-only checks of instance identity, health, build, and prerequisites.       |
| Drive    | Real entry points, exact actions, expected results, and reset conditions.      |
| Evidence | Action and resulting state, side effects, conditions, and durable destination. |
| Cleanup  | Owned process/resource teardown; preserve captured evidence.                   |

For each in-scope feature, write a [recipe](references/feature-recipe.md): entry points, actions,
expected results, evidence to capture, and cleanup.
Reuse an existing feature index or place recipes beside the generated skill.
Start with representative requested features; identify unmapped scope rather than claiming
completeness.
Reference authoritative contracts; the map owns interaction recipes, not another copy of the Spec.
Document shipped helpers and make executable scripts runnable through their stated invocation.
Observe what dry-run or test modes actually skip; their names do not prove isolation.

## 3. Exercise before handoff

Run the generated instructions: launch, doctor, drive a mapped behavior, capture results, and clean
up.
Run cleanup after failed attempts too. Kill only owned processes; preserve the user's state.
Confirm evidence survives cleanup and supports the claimed result.
One exercised feature validates that recipe, not the whole map; name remaining coverage.
A procedure that was not executed remains a draft. Do not report generated instructions as proof.

Keep acceptance judgments and evidence links in the owning Task when one exists. Place substantial
reports and supporting files in workflow/docs/ or their existing location; retain run conditions.
For contract gaps, apply [keep-intent-aligned](../keep-intent-aligned/SKILL.md) and return them to
design.
Report locations, exercised scope, evidence, limits, and cleanup.
Include the audit trigger and a link to this audit checklist in the generated verifier so a later
coworker can find it. Do not start a broad audit or schedule upkeep merely because creation
finished.
