# Workflow

A portable engineering skill suite for Codex, Claude Code, and Agent Skills-compatible tools.
Develop a Plan, prepare Tasks, specify module behavior, then execute the work you authorize.

Plans separate outcomes (what must work), decisions (chosen approaches), and verification targets
(how to establish correctness). Specs refine module requirements into invariants. Tests and other
checks provide evidence for those targets; run results belong in Tasks.

New here? Read the [onboarding guide](ONBOARDING.md) for skill selection and a first workflow.

## Start with a playbook

Ask `workflow` to use a named playbook with your goal:

- [Reimagine](workflow/playbooks/reimagine.md): research stronger approaches through speed,
  altitude, depth, and range before choosing a direction.
- [Multi-phase plan](workflow/playbooks/multi-phase-plan.md): agree on outcomes, verification,
  and bounded work before execution.
- [Feature](workflow/playbooks/feature.md): take a behavior change through preparation and
  authorized implementation, review, and verification.
- [Bug fix](workflow/playbooks/bug-fix.md): reproduce a defect, diagnose its cause, and verify repair.
- [Perf issue](workflow/playbooks/perf-issue.md): investigate a measured performance problem.
  Use [Hillclimb](workflow/playbooks/hillclimb.md) for repeated experiments toward an agreed target.

For example: “Use workflow's Reimagine playbook on this project's playbooks. Return recommendations.”
Playbooks coordinate skills; they are not separate skill invocations.
Browse [all 24 playbooks](ONBOARDING.md#all-playbooks), grouped by purpose.

## Install locally

Run from your test project's root. Node.js and npm are required.

```sh
npx skills@1.7.2 add /Users/arpit/Developer/workflow/skills/suites/workflow --skill '*' --agent codex claude-code
```

Replace the source path when your checkout is elsewhere. Remove an agent name to target only one.
Install the complete Workflow suite. Other suites have separate installation commands in the
[repository guide](../../README.md).

## Install from GitHub

```sh
npx skills@1.7.2 add https://github.com/heyitsarpit/workflow/tree/main/suites/workflow --skill '*' --agent codex claude-code
```

This installs the published repository revision. Local unpublished edits require the local command.

The installer keeps the editable suite in `.agents/skills/` for Codex and links Claude Code's
`.claude/skills/` to it. Setup changes stay within this project and are shared by both agents.
Repository guidance, suite documentation, and development scripts are not installed.

## Set up and start

1. Invoke `setup-workflow` in your agent. In Claude Code, use `/setup-workflow`.
   Setup asks for missing intent, confirms model preferences, and records available tool commands.
   Missing prerequisites remain visible; installing these skills does not install the workflow CLI.
2. Define the project's lint and formatter commands during setup. Setup writes the installed
   `workflow-configuration/references/tools.md`; implementation must clear errors and warnings.
3. Invoke `workflow` and describe the goal. Develop and review the Plan, then request
   Tasks and module Specs as needed. Preparation phases return their results and recommend what
   to do next. Authorize a Task or Task set when ready; implementation, checks, review, and repair
   continue within that scope. Explicit requests covering several phases remain effective.

Use project-local installs: setup edits the installed suite for this repository.

## Update

Save project-specific edits, including workflow-configuration records, before updating. Rerun the
install command to refresh the suite, then run setup and restore the confirmed project configuration.
Do not combine an editable install with a plugin installation of the same suite.

## Validate before shipping

Run from the repository root.

```sh
python3 -m venv .venv
.venv/bin/python -m pip install -r requirements-dev.txt
.venv/bin/python scripts/check-install.py
```

The check installs each suite into a temporary project, validates Workflow metadata and links,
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
