# Skills

Engineering skills for Codex, Claude Code and other Agent Skills-compatible tools, grouped into separately
installable suites.

## Suites

| Suite | Contents | Guide |
|---|---|---|
| Workflow | Planning, design, implementation, review and verification | [Workflow](suites/workflow/README.md) |
| Effect | Systems design and source-backed API documentation | [Effect](suites/effect/README.md) |
| Engineering | API design, modeling, practices and review | [Engineering](suites/engineering/README.md) |

Specialist skills in Effect and Engineering were copied from Flow State without changing their instructions. Some
retain Flow State paths, policies or toolchain assumptions, so they are not all project-neutral.
`flow-state-module-refactor` remains project-local; there is no Flow State suite. Retired skills are deleted; Git
history keeps them.

> Do not install the repository root with a wildcard. Select a suite directory to exclude the other suites.

## Install

Run the chosen command from your application's root. Node.js and npm are required. Remove an agent name to install for
only one agent. The installer links Claude Code to the same project-local copies in `.agents/skills/`.

### From a local checkout

```sh
# Workflow: link only `workflow` and `workflow-cli`; the rest are read from the checkout by path
npx skills@1.7.2 add /Users/arpit/Developer/workflow/skills/suites/workflow --skill workflow --skill workflow-cli --agent codex claude-code

# Effect
npx skills@1.7.2 add /Users/arpit/Developer/workflow/skills/suites/effect --skill '*' --agent codex claude-code

# Engineering
npx skills@1.7.2 add /Users/arpit/Developer/workflow/skills/suites/engineering --skill '*' --agent codex claude-code
```

Run several commands to install several suites. Replace the path with your checkout's location.

### From GitHub

Replace `workflow` with `effect` or `engineering` to select another suite. For Workflow, link those two skills only
(see the [Workflow guide](suites/workflow/README.md#install)).

```sh
npx skills@1.7.2 add https://github.com/heyitsarpit/workflow/tree/main/suites/workflow --skill workflow --skill workflow-cli --agent codex claude-code
```

This installs the published revision. Use the local commands for unpublished changes.

## Dependencies and project assumptions

- Workflow: download the complete suite and link only `workflow` and `workflow-cli`. Its playbooks hand sibling skills
  to agents by path, found through the `skills` array in `workflow/config.json`.
- Effect: install both skills together; they reference each other's guidance.
- Engineering review of Effect code uses the Effect suite when those specialist lenses apply.
- Workflow-aware engineering review requires the consuming project's Plans, Tasks and tools. Copying a skill does not
  install those tools or adopt its policies in another project.

## Validate

Run from this repository's root:

```sh
uv run --with pyyaml python scripts/validate-suite.py     # metadata, declared dependencies and links
uv run --with pyyaml python -m unittest discover -s scripts -p 'test_*.py'
```

`scripts/check-install.py` installs each suite into a temporary project (it runs `npx`, so it needs network access)
and checks suite selection, installed file contents and shared agent copies. Set up its environment first:

```sh
python3 -m venv .venv
.venv/bin/python -m pip install -r requirements-dev.txt
.venv/bin/python scripts/check-install.py
```

These checks cover installation, not agent behavior. Suite conventions are in [AGENTS.md](AGENTS.md); the Workflow
suite's design is in [suites/workflow/DESIGN.md](suites/workflow/DESIGN.md).

## History

Skills moved inside the original Workflow repository, and its Git history remains intact. Follow a skill through its
rename:

```sh
git log --follow -- suites/workflow/to-spec/SKILL.md
```
