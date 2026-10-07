# Suite conventions

## Skill classification

- Set `metadata.kind` to `principle` or `procedure` in each skill's frontmatter.
- Principles guide judgment across phases. Procedures describe a bounded method or workflow.
- Procedures load relevant principles by path; keep each rule in its owning skill.

## Skill loading

- Ship supporting skills with `disable-model-invocation: true` in `SKILL.md`.
- Also set `policy.allow_implicit_invocation: false` in `agents/openai.yaml`.
- Keep both settings in sync. Leave these restrictions off the future auto-mode router.

The first setting controls automatic selection in Claude Code, Pi, and Cursor.
The second provides Codex's corresponding invocation policy.
We ship both so users do not need to adapt the files for their harness.

## Writing and edits

- Write fact-first prose with short sentences and useful bullets.
- Make surgical changes for small requests. Preserve unrelated content.
- Keep authored Markdown source lines at most 100 characters.

## Skill development

- Maintain the suite outline before implementation.
- Write, review, and finish one skill at a time before starting another.
- Separate agreed requirements from proposals. Do not invent project conventions.
