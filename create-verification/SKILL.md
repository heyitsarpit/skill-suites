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

Create and exercise a project-local verifier when none exists. Audit an existing verifier when
requested or when product changes or failed runs make its recipes stale.

For an audit, load the [audit checklist](references/audit.md) and declare its scope before driving.
An ordinary feature check does not require a complete-map audit.

Use [design-for-verification](../design-for-verification/SKILL.md) to choose targets and evidence,
[testing-policy](../testing-policy/SKILL.md) for checks, and [writing](../writing/SKILL.md) for
prose.

## 1. Interview the repository, not the user

Read relevant Plan outcomes, Task acceptance, and Spec guarantees alongside the code and docs. Keep
product intent in those artifacts; link to it instead of copying its narrative.

Answer these questions from the repository. Ask the user only for information the repository cannot
answer.

- **Surface:** Which user-facing surfaces exist: UI, CLI, service API, or library boundary? Choose
  the primary surface and note other surfaces that matter.
- **Run:** Which documented commands build and start it? Record ports, environment, seed state,
  authentication, readiness signals, and cleanup.
- **Drive:** Which existing harness or interaction tool can reach the real user path? Prefer project
  harnesses; otherwise choose a browser driver, PTY, HTTP client, or public API that fits the
  surface. Use stable handles such as accessible names, prompt text, and route paths.
- **Observe:** Which outputs and side effects prove behavior, such as responses, exit codes, stored
  state, logs, or traces? Record revision, build, environment, and fixture identity.
- **Isolate:** Which ports, data directories, profiles, and shared services can overlap? Use
  resources owned by this run or an explicitly designated test instance.

Do not mutate a user's live session. If the project cannot build or start, report the failed command
and cause. Fix startup only when the request authorizes that repair. For an irrelevant missing
asset, use temporary verification scaffolding only within scope. Mark it as scaffolding and remove
it in cleanup. Unresolved startup leaves the verifier a draft.

## 2. Generate the verifier

Use the project's established skill location or an explicit destination. Do not invent an
installation path, model configuration, or workflow artifact schema.

Give the generated `SKILL.md` a name and a description naming the app, surface, and invocation
trigger.
Set `metadata.kind: procedure`. Keep it explicit-only: set
`disable-model-invocation: true` and set `policy.allow_implicit_invocation: false` in
`agents/openai.yaml`. Keep both settings in sync.

Write exact instructions grounded in the project for these sections:

- **Launch:** build and start commands, isolated state, readiness, and resource ownership.
- **Doctor:** read-only checks for instance identity, health, build, and prerequisites.
- **Drive:** real entry points, exact actions, stable handles, expected results, and reset
  conditions.
- **Evidence:** actions and resulting state, side effects, conditions, and durable destination.
- **Cleanup:** teardown of owned processes and resources while preserving captured evidence.
- **Helpers:** shipped scripts, executable permissions, and their exact invocation.

Prove the real user path. Capture the action and resulting state, then verify important side
effects. Apply testing-policy to the boundary exercised; substituted dependencies cannot establish
full E2E. When using dry-run or test modes, inspect files, network activity, or Git refs to learn
what they skip.

## 3. Seed the feature map

Reuse the existing feature index and recipes. Otherwise create `features/README.md` and one file per
mapped feature beside the generated skill. Find features through routes, commands, menus, and docs.
Start with requested features; for broad scope, aim for the top 3–5. List the unmapped scope.

Follow the [feature recipe](references/feature-recipe.md). Give each entry point a concrete action
and observable result. A convenient route does not prove the feature's other entry points. Reference
authoritative contracts; the map owns interaction recipes, not another copy of the Spec.

## 4. Prove the generated verifier before handoff

Run the generated instructions once: launch, doctor, drive one mapped feature, capture evidence, and
clean up. One exercised feature validates that recipe, not the full map; name remaining coverage.

Run cleanup after failed attempts too. Kill only resources this run owns. After cleanup, confirm the
captured evidence still exists and supports the claimed result. A procedure you did not execute is a
draft, not proof.

Keep acceptance judgments and evidence links in the owning Task when one exists. Put substantial
reports and supporting files in `workflow/docs/` or their existing location, with run conditions.
For contract gaps, apply [keep-intent-aligned](../keep-intent-aligned/SKILL.md) and return them to
design. Report locations, exercised scope, evidence, limits, and cleanup.

## 5. Offer the audit

Include the audit trigger and a link to [the audit checklist](references/audit.md) in the generated
verifier. Do not start a broad audit or schedule upkeep just because creation finished.
