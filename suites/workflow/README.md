# Workflow

A portable engineering skill suite for Codex, Claude Code, and Agent Skills-compatible tools.
You stay in the front seat: you choose what to run, agents carry out bounded work, and every
result comes back with its evidence.

Plans are the project's Architecture Decision Record (ADR): outcomes, decisions with their
reasons, and verification targets. Specs hold module Requirements and
Invariants. Tasks hold bounded work and the evidence that it passed.

New here? Read the [onboarding guide](ONBOARDING.md). Building the suite? Read
[DESIGN.md](DESIGN.md).

## What is in the box

Every name says what it is:

| Prefix | What it is |
|---|---|
| `workflow` | The router: explains the suite and tells you what to run next |
| `roadmap` | Chooses and orders the playbooks and skills that fit a task, as a roadmap |
| `playbook-*` | Ten units of work you assign: prototype, plan, specify, build, fix, performance, reimagine, understand, ship, improve-skills |
| `principle-*` | Beliefs that shape judgment everywhere, such as design for verification |
| `policy-*` | Standards for one kind of work: code composition, testing, records, authority |
| no prefix | Skills: one method each, such as `to-spec`, `execute-task`, or `diagnose` |

Not sure where to start? Read [ONBOARDING](ONBOARDING.md), or ask `workflow`.

## Install locally

Run from your project's root. Node.js and npm are required.

```sh
npx skills@1.7.2 add /Users/arpit/Developer/workflow/skills/suites/workflow --skill '*' --agent codex claude-code
```

Replace the source path with your checkout's location. Remove an agent name to target only one.
Install the complete suite; playbooks hand their skills to agents by installed path. Other suites
have separate installation commands in the [repository guide](../../README.md).

## Install from GitHub

```sh
npx skills@1.7.2 add https://github.com/heyitsarpit/workflow/tree/main/suites/workflow --skill '*' --agent codex claude-code
```

This installs the published revision. Local unpublished edits need the local command.

The installer keeps the editable suite in `.agents/skills/` for Codex and links Claude Code's
`.claude/skills/` to it, so setup changes are shared by both agents. Repository guidance, suite
documentation, and development scripts are not installed.

## Set up and start

1. Run `setup-workflow` (in Claude Code, `/setup-workflow`). It records the workflow CLI, lint, and
   formatter commands in the installed `setup-workflow/references/tools.md`, confirms model
   preferences, and offers to add a short principles block to AGENTS.md and CLAUDE.md.
   Installing the suite does not install the [workflow
   CLI](https://github.com/heyitsarpit/spec-lang).
2. Run `workflow` and describe what you want. It names the playbook for a small request, or
   sends a larger task to `roadmap`, which writes a roadmap under `workflow/roadmaps/`.
3. Run each playbook when you are ready. Each one stops at its endpoint and recommends the next.
   Commits, PRs, merges, and deploys happen only when you ask.

Use project-local installs: setup edits the installed suite for this repository.

## Update

Save project-specific edits, including `setup-workflow` records, before updating. Rerun the
install command, then rerun setup and restore the confirmed configuration.
Do not combine an editable install with a plugin installation of the same suite.

## Validate before shipping

Run from the repository root.

```sh
python3 -m venv .venv
.venv/bin/python -m pip install -r requirements-dev.txt
.venv/bin/python scripts/check-install.py
```

The check installs each suite into a temporary project, validates metadata, declared dependencies,
and links, and proves both agents share an editable tools record without modifying the source
checkout. It checks installation, not agent behavior; run trials with `eval` before claiming
behavior.

## Credits

The main credit goes to [Poteto](https://x.com/poteto) and pstack. This project began with the
intent of forking Poteto's skills, whose engineering principles and procedures provided its
starting point. It evolved into a full rewrite around the workflow CLI and spec-lang, with
verifiability at the core of building any project: define what correctness means, make it
checkable, and gather evidence throughout development.

[Matt Pocock's skills](https://github.com/mattpocock/skills) also informed the suite's planning,
task decomposition, and approach to writing focused skills.
