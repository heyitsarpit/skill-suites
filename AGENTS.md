# Suite conventions

## Skill classification

Workflow-specific classification and invocation policies apply to `suites/workflow/`.
Copied specialist skills retain their source metadata and policies.

- Set `metadata.kind` to `principle`, `procedure`, or `policy` in each skill's frontmatter.
- Principles guide judgment across phases. Procedures describe a bounded method or workflow.
- Policies define working standards and constraints. Apply them on relevant surfaces.
- Procedures invoke relevant principles and policies by registered name; keep full rules in their
  owning skills.
- The mode can name inlined or diffused principles without creating a skill for each one.

Use focused skill invocations where they improve the method. Do not require a principle catalogue.

## Skill invocation

- Invoke other skills by registered name: Use the `writing` skill to draft a Plan.
- Use each harness's native skill-loading mechanism. Do not assume a tool named `Skill` exists.
  - Codex: select the named skill and load its discovered instructions.
  - Claude Code: invoke the named skill through the `Skill` tool.
  - Cursor: use the named skill through its native skill discovery and loading.
  - Pi: read the named skill's discovered entrypoint and follow its instructions.
  - OpenCode: invoke the `skill` tool with the registered name.
- Keep `policy.allow_implicit_invocation: false` in supporting skills' `agents/openai.yaml`.
  Keep automatic selection enabled for workflow. Named dependency loading remains to be verified
  in Codex with this policy; do not equate it with a filesystem access restriction.
- Omit `disable-model-invocation` for internally used skills so Claude Code can invoke them.
- Keep read links for a skill's own supporting references. Only the owner selects its references.
- Reading a discovered entrypoint is native loading in Codex and Pi, not a separate fallback.
  If a required skill cannot be discovered or loaded, report the missing capability.
- setup-workflow owns writes to installed workflow-configuration records. Consumers invoke lookup.

## Architecture

Read [outline.md](suites/workflow/outline.md) before Workflow suite changes.
Use the `coordination-policy` skill for routing and delegation.
Write for the assigned reader; keep discovery upstream and operational invariants local.
Obvious top-level conversational skills need no role declaration or artificial hierarchy.
Keep `agent:` phase assignments in playbooks; record role/model defaults in workflow-configuration.
Setup writes role/model preferences; workflow-configuration returns them. Playbooks select staffing
after the work is known.
Specialist skills define reusable methods.
Write skills as standalone methods. Keep phase progression and cross-workflow routing in playbooks.
Internal comparison, review, and repair steps remain part of the methods that need them.

## Writing and edits

- Write fact-first prose with short sentences and useful bullets.
- Make surgical changes for small requests. Preserve unrelated content.
- Change only passages needed to fix an identified problem.
  Preserve wording and structure elsewhere.
- Keep authored Markdown source lines at most 100 characters.

## Author cohesive skills

- Use the `writing` skill before drafting or revising prose.
  Keep instructions explicit, simple and short.
- Give each procedure a distinct trigger, responsibility, and result. Reuse existing owners before
  adding a skill or duplicating a method.
- Check relevant core principles before writing or revising a procedure. Resolve conflicts with
  their owning guidance; do not silently introduce a competing rule.
- Reference each needed principle or procedure where it applies. State when to invoke it and what
  to apply or return. Keep its full rules in the owner; do not load unrelated principles by default.
- When shortening, preserve useful methods, references, checks, and exceptions.
- Remove caller/playbook/record-writer machinery from ordinary skills. Keep domain ownership.
- Require writing where substantial prose authoring is part of the method: Plans, Specs, Tasks,
  skill instructions, or explanations. Place the instruction at the relevant writing step.
  Do not add it to technical methods merely because they return findings or status.
- Invoke workflow-cli when its artifact mechanics are needed.

## Skill development

- Maintain the suite outline before implementation.
- For this rewrite, use batches of five skills with one writer per skill.
  The primary agent reviews and corrects the batch before starting the next.
- Separate agreed requirements from proposals. Do not invent project conventions.
