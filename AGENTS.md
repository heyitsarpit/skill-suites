# Suite conventions

## Skill classification

- Set `metadata.kind` to `principle`, `procedure`, or `policy` in each skill's frontmatter.
- Principles guide judgment across phases. Procedures describe a bounded method or workflow.
- Policies define working standards and constraints. Apply them on relevant surfaces.
- Procedures load relevant principles and policies by path; keep full rules in their owning skills.
- The mode can name inlined or diffused principles without creating a skill for each one.

## Skill loading

- Ship supporting skills with `disable-model-invocation: true` in `SKILL.md`.
- Also set `policy.allow_implicit_invocation: false` in `agents/openai.yaml`.
- Keep both settings in sync. Leave these restrictions off the workflow-auto-mode conversational
  mode.

The first setting controls automatic selection in Claude Code, Pi, and Cursor.
The second provides Codex's corresponding invocation policy.
We ship both so users do not need to adapt the files for their harness.

## Architecture

Read [outline.md](outline.md) before suite changes. Apply
[coordination-policy](coordination-policy/SKILL.md) to routing and delegation.
Write for the assigned reader; keep discovery upstream and operational invariants local.
Obvious top-level conversational skills need no role declaration or artificial hierarchy.
Keep `agent:` phase assignments in playbooks; define role/model defaults in setup-workflow.
Setup holds role/model preferences. Playbooks select staffing after the work is known.
Specialist skills define reusable methods.
Give composite procedures to coordinators; give workers exact substantive references or sections.

## Writing and edits

- Write fact-first prose with short sentences and useful bullets.
- Make surgical changes for small requests. Preserve unrelated content.
- Keep authored Markdown source lines at most 100 characters.

## Author cohesive skills

- Use [writing](writing/SKILL.md) for prose. Keep instructions explicit, simple and short.
- Give each procedure a distinct trigger, responsibility, and result. Reuse existing owners before
  adding a skill or duplicating a method.
- Check relevant core principles before writing or revising a procedure. Resolve conflicts with
  their owning guidance; do not silently introduce a competing rule.
- Reference each needed principle or procedure where it applies. State when to load it and what
  to apply or return. Keep its full rules in the owner; do not load unrelated principles by default.
- When shortening, preserve necessary references and handoffs. Check that inputs, decisions,
  outputs, and ownership still agree with the linked skills.

## Skill development

- Maintain the suite outline before implementation.
- Write, review, and finish one skill at a time before starting another.
- Separate agreed requirements from proposals. Do not invent project conventions.
