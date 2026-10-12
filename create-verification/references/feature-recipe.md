
# Feature map and recipes

Reuse the project's feature index. For a new map, create features/README.md with shared
prerequisites, driving conventions, proof rules, and links to each feature file.

Write one recipe per mapped user-facing feature. Use the existing format or these four sections:

| Section | Required content |
|---|---|
| Sub-features | User-visible behaviors and relevant Plan, Task, or Spec references. |
| How to get to it (user POV) | Every mapped entry point and its prerequisites. |
| Driving it with <harness> | Exact actions, commands or selectors, expected results, and proof. |
| Gotchas | Reset, cleanup, traps, limits, and evidence-invalidating conditions. |

Put build, instance identity, health, authentication, seeded state, and dependency prerequisites
before the drive steps. Pair each action with its observable result. Use real handles found in the
project; leave no placeholders in a generated recipe.

Capture side effects and a second read after mutation when relevant. Record skipped or unreachable
entry points with the attempted action and unmet prerequisite. One route does not prove other
routes; a screenshot alone does not prove persistence.

Link product requirements from their owners. The map owns recipes, not another copy of the Spec. Map
IDs do not create a new workflow reference type. Keep expected behavior intact when a run fails.
