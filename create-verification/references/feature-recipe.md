# Feature recipe

Maintain one index of mapped features and entry points. Follow existing project organization.
Each recipe contains:

- Feature and relevant Plan, Task, or Spec references, when available.
- Entry points and prerequisites: build, authentication, seeded state, and required dependencies.
- Exact driver actions paired with observable results; include important alternate entry points.
- Proof to capture, including side effects and a second read after mutation when relevant.
- Reset, cleanup, known limitations, and conditions that invalidate the evidence.

Use real selectors, commands, endpoints, and file paths discovered in the project.
Keep product requirements in their owning artifacts; link them rather than copying their narrative.
Map IDs identify recipes; they do not introduce a new spec-lang reference type.
Record skipped or unreachable entry points with the attempted action and unmet prerequisite.
A successful route does not prove other entry points. Screenshots alone do not prove persistence.
Do not use the recipe to weaken a guarantee or replace real behavior with a test-only shortcut.
