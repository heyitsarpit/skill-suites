# Suite conventions

## Skill loading

- Ship supporting skills with `disable-model-invocation: true` in `SKILL.md`.
- Also set `policy.allow_implicit_invocation: false` in `agents/openai.yaml`.
- Keep both settings in sync. Leave these restrictions off the future auto-mode router.

The first setting controls automatic selection in Claude Code, Pi, and Cursor.
The second provides Codex's corresponding invocation policy.
We ship both so users do not need to adapt the files for their harness.

## Writing and edits

- Read `writing/SKILL.md` before authoring or revising suite prose.
- Make surgical changes for small requests. Preserve unrelated content.
- Keep authored Markdown source lines at most 100 characters.
