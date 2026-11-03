# Suite conventions

Read [suites/workflow/DESIGN.md](suites/workflow/DESIGN.md) before changing the Workflow suite.
It is the source of truth for kinds, naming, dependencies, and how to rewrite safely.
Copied specialist skills in `suites/effect/` and `suites/engineering/` keep their source metadata
and policies.

## Kinds and names (Workflow suite)

| Kind | Name | `metadata.kind` |
|---|---|---|
| Entry points | `workflow`, `roadmap` | `procedure` |
| Playbook | `playbook-*` | `playbook` |
| Principle | `principle-*` | `principle` |
| Policy | `policy-*` | `policy` |
| Skill | no prefix | `procedure` |

- A principle shapes judgment across all work. A policy is the standard for one kind of work.
  A skill is one method. A playbook combines skills into one assignment with an endpoint.
- Skills list the principles and policies they apply in `metadata.applies`.
  Playbooks list the skills they run in `metadata.uses`. The validator checks both.
- A skill never requires another procedure skill. It may suggest one. Playbooks combine skills.

## Referencing packages

- Name packages in backticks: "apply `policy-testing`", "run `execute-task`".
  Do not write "Use the `name` skill"; the validator rejects it.
- Whoever delegates work hands over installed `SKILL.md` paths, not names
  (see `policy-delegation`). Name-only loading failed in trials in both harnesses.
- Keep read links for a package's own references only. Never link into another package's files.
- `workflow`, `roadmap`, and `playbook-*` set `allow_implicit_invocation: true` in
  `agents/openai.yaml`; every other package sets it to `false`. Omit `disable-model-invocation`.

## Writing and edits

- Apply `policy-writing`: fact-first prose, short sentences, direct instructions.
- Keep authored Markdown lines at most 100 characters, except tables and long links.
- Make surgical changes for small requests. Preserve unrelated content.
- For a substantial rewrite, inventory every obligation first and account for each one as kept,
  moved, or dropped with a reason. Keep the inventory in a scratch file or the PR description, not
  in the repository.
- To retire a package, delete it and add its name to `RETIRED` in `scripts/validate-suite.py`. Git
  history keeps the text.

## Validation

```sh
uv run --with pyyaml python scripts/validate-suite.py
uv run --with pyyaml python -m unittest discover -s scripts -p 'test_*.py'
```

Structural validation does not prove behavior. Test behavior changes with `eval` trials in Codex
and Claude Code.
