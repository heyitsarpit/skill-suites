# Skills

Engineering skills grouped into separately installable suites.
The existing Workflow repository and its Git history remain intact.

## Suites

| Suite | Contents | Guide |
|---|---|---|
| Workflow | Planning, design, implementation, review, and verification | [Workflow](suites/workflow/README.md) |
| Effect | Systems design and source-backed API documentation | [Effect](suites/effect/README.md) |
| Engineering | API design, modeling, practices, and review | [Engineering](suites/engineering/README.md) |

Specialist skills were copied from Flow State without changing their instructions.
Some retain Flow State paths, policies, or toolchain assumptions. They are not all project-neutral.
`flow-state-module-refactor` remains project-local; there is no Flow State suite.

Retired skills live in `archived/`. Do not install the repository root with a wildcard.
Select a suite directory to exclude other suites and archives.

## Install from a local checkout

Run the chosen command from your application's root. Node.js and npm are required.

```sh
# Workflow
npx skills@1.7.2 add /Users/arpit/Developer/workflow/skills/suites/workflow --skill '*' --agent codex claude-code

# Effect
npx skills@1.7.2 add /Users/arpit/Developer/workflow/skills/suites/effect --skill '*' --agent codex claude-code

# Engineering
npx skills@1.7.2 add /Users/arpit/Developer/workflow/skills/suites/engineering --skill '*' --agent codex claude-code
```

Run multiple commands when you need multiple suites. Installed skills share the normal flat
`.agents/skills/` directory. The installer links Claude Code to the same project-local copies.
Remove an agent name to install for only one agent.

## Install from GitHub

Replace `workflow` with `effect` or `engineering` to select another suite:

```sh
npx skills@1.7.2 add https://github.com/heyitsarpit/workflow/tree/main/suites/workflow --skill '*' --agent codex claude-code
```

These paths become available after the reorganization is committed and pushed.
Use local installation commands for unpublished changes.

## Dependencies and project assumptions

- Install Workflow as a complete suite; its playbooks hand sibling skills to agents by installed path.
- Install both Effect skills together; they reference each other's guidance.
- Engineering review of Effect code uses the Effect suite when those specialist lenses apply.
- Workflow-aware engineering review requires the consuming project's Plans, Tasks, and tools.
  Copying a skill does not install those tools or adopt its policies in another project.

## Validate installation

Run from this repository's root:

```sh
python3 -m venv .venv
.venv/bin/python -m pip install -r requirements-dev.txt
.venv/bin/python -m unittest discover -s scripts -p 'test_*.py'
.venv/bin/python scripts/check-install.py
```

Checks cover suite selection, installed file contents, archive exclusion, and shared agent copies.
Workflow checks also validate metadata, invocation policies, links, and editable configuration.
Installation checks do not prove agent behavior.

## History

Skills moved inside the original repository. Follow an individual skill through its rename:

```sh
git log --follow -- suites/workflow/to-spec/SKILL.md
```
