# Worker brief

Start each worker with fresh context (`fork_turns: none` in Codex). Give it enough to work without
your chat history. Use a short paragraph for a small assignment, but keep every field below.
Before writes, the worker confirms its working directory matches the assigned checkout root and
corrects it if not. Use the same root for `--root`.

- **Goal:** the requested result and how it serves the project objective.
- **Scope:** the slice, absolute checkout root, write paths, environment, and integration base.
  Distinguish an isolated checkout from the setup project root. Name forbidden changes.
  Include build and output write scopes for checkers, even when they only read source.
- **Authority:** what the worker may do under `policy-authority`, carried into every spawned or
  resumed brief. Read-only assignments forbid code and record edits.
- **Context:** paths to the relevant Plan, Task, and Spec records, current source, and upstream
  findings. Include the established CLI invocation, capabilities, conditions, and evidence
  validity. Link supporting files in `workflow/reference/` or their existing locations.
- **Method:** absolute paths to each installed `SKILL.md` to read before starting, plus every
  principle and policy listed in their `metadata.applies`. Ask the worker to report any file it
  could not read. Give the skills root and say that any other package named in backticks lives at
  `<skills-root>/NAME/SKILL.md`. Fill prompt templates with the actual question and inputs.
- **Role and model:** the role, and the model and effort from `setup-workflow`'s records or an
  explicit override.
- **Acceptance:** observable criteria, check commands or recipes, and required conditions.
  Implementation work needs the configured lint and format commands and their final output.
- **Budget:** time or attempt limit, stopping condition, and what to return if blocked.
- **Open questions:** unresolved decisions the worker must not settle itself.
- **Return:** the return boundary (where to stop), result, changed paths and revision, checks run
  with conditions, findings, and gaps.

Workers apply their assigned methods and constraints. They do not start later phases.
Assign checking, integration, and record writes explicitly.

Include the user's material constraints explicitly. A remote worker needs accessible copies or
inline context; local-only paths do not reach it. Relay changed contracts before dependent work
resumes. Use exact commit SHAs or captured snapshots for revision identity.
Measurement assignments name both revisions, the workload, the sample count, what one sample
measures, run order, and environment. Require those conditions in the result; do not infer them
from the number.

## Example: implementation handoff

Replace these paths, revisions, commands, and limits with established facts.

```text
Role: author (implementation), model inherited.
Goal: Make repeated cancellation safe under the accepted request contract.
Context: /repo/workflow/tasks/Requests/P1.task (@task.Requests.T3), /repo/src/request.spec.
Base: commit 4f2c1e9 with no uncommitted changes. Root: /repo.
Method: read before starting, and report any file you cannot read:
  /repo/.agents/skills/execute-task/SKILL.md
  /repo/.agents/skills/policy-testing/SKILL.md
  /repo/.agents/skills/policy-code-composition/SKILL.md
  /repo/.agents/skills/principle-claim-only-what-you-checked/SKILL.md
  Other packages named in backticks live at /repo/.agents/skills/NAME/SKILL.md.
Scope: /repo/src/request.ts and /repo/test/request.test.ts. Preserve unrelated changes.
Authority: edit within scope and run checks. No commits.
Checks: npm test -- request.test.ts; lint and format per setup-workflow's tools record.
Acceptance: cancel twice without repeated side effects; completed requests remain unchanged.
Budget: 30 minutes. Stop after the patch and self-checks; acceptance is checked separately.
Return: patch, base and snapshot identity, checks run with conditions, unresolved gaps.
```

The checker gets its own brief: the `check-task` path, the Task, the patch, and the evidence.
