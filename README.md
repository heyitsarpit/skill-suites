# Workflow

A portable engineering skill suite for Codex, Claude Code, and Agent Skills-compatible tools.
Develop a Plan, prepare Tasks, specify module behavior, then execute the work you authorize.

Plans separate outcomes (what must work), decisions (chosen approaches), and verification targets
(how to establish correctness). Specs refine module requirements into invariants. Tests and other
checks provide evidence for those targets; run results belong in Tasks.

New here? Read the [onboarding guide](ONBOARDING.md) for skill selection and a first workflow.

## Install locally

Run from your test project's root. Node.js and npm are required.

```sh
npx skills@1.7.2 add /Users/arpit/Developer/workflow/skills --skill '*' --agent codex claude-code
```

Replace the source path when your checkout is elsewhere. Remove an agent name to target only one.
Install all skills together: their references depend on sibling directories.

## Install from GitHub

```sh
npx skills@1.7.2 add heyitsarpit/workflow --skill '*' --agent codex claude-code
```

This installs the published repository revision. Local unpublished edits require the local command.

The installer keeps the editable suite in `.agents/skills/` for Codex and links Claude Code's
`.claude/skills/` to it. Setup changes stay within this project and are shared by both agents.
Root `AGENTS.md`, `outline.md`, and development scripts are not installed.

## Set up and start

1. Invoke `setup-workflow` in your agent. In Claude Code, use `/setup-workflow`.
   Setup asks for missing intent, confirms model preferences, and records available tool commands.
   Missing prerequisites remain visible; installing these skills does not install the workflow CLI.
2. Define the project's lint and formatter commands during setup. Setup writes the installed
   `setup-workflow/references/lint.md`; implementation must clear errors and warnings.
3. Invoke `workflow` and describe the goal. Develop and review the Plan, then request
   Tasks and module Specs as needed. Preparation phases return their results and recommend what
   to do next. Authorize a Task or Task set when ready; implementation, checks, review, and repair
   continue within that scope. Explicit requests covering several phases remain effective.

Use project-local installs: setup edits the installed suite for this repository.

## Update

Save project-specific edits, including `lint.md`, before updating. Rerun the install command to
refresh the suite, then run setup and restore the confirmed project configuration.
Do not combine an editable install with a plugin installation of the same suite.

## Validate before shipping

```sh
python3 -m venv .venv
.venv/bin/python -m pip install -r requirements-dev.txt
.venv/bin/python scripts/check-install.py
```

The check installs all skills into a temporary project, validates metadata and packaged links,
and proves both agents share an editable lint reference without modifying the source checkout.
CI runs the same check. This checks installation, not agent execution; run real workflow trials
before claiming autonomous behavior.

## Credits

The main credit goes to [Poteto](https://x.com/poteto) and pstack. This project began with the
intent of forking Poteto's skills, whose engineering principles and procedures provided its
starting point. It eventually evolved into a full rewrite around the workflow cli and spec-lang ,
with verifiability at the core of building any project: define what correctness means, make it
checkable, and gather evidence throughout development.

[Matt Pocock's skills](https://github.com/mattpocock/skills) also informed the suite's planning,
task decomposition, and approach to writing focused skills.
