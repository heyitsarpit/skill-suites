# Workflow

A portable engineering skill library for Codex, Claude Code and Agent Skills-compatible tools. You stay in the front
seat: you choose what to run, agents carry out bounded work, and every result comes back with its evidence.

| Record | Holds |
|---|---|
| Plan | The project's Architecture Decision Record (ADR): outcomes, decisions with reasons, verification targets |
| Spec | Module Requirements and Invariants |
| Task | Bounded work and the evidence that it passed |
| Epic | A whole job: its phases, how each is verified, its loop and its notes |

New here? Read the [onboarding guide](ONBOARDING.md). Building the library? Read [DESIGN.md](DESIGN.md).

## What is in the box

Every name says what it is:

| Prefix | What it is |
|---|---|
| `workflow` | The router: explains the skill library and tells you what to run next |
| `to-epic` | Writes the Epic (`wiki/tasks/<EPIC>/epic.task`): its phases and Tasks, from the Plan |
| `build-a-loop` | Entry point for long work: recommends the missing step, then writes the loop into the Epic |
| `collaboration` | Entry point for work with you present: rounds, proposals and their lifecycle in `wiki/` |
| `playbook-*` | Ten units of work you assign, such as prototype, plan, specify, build, fix, ship |
| `principle-*` | Beliefs that shape judgment everywhere, such as design for verification |
| `policy-*` | Standards for one kind of work: code composition, testing, records, authority |
| no prefix | Skills: one method each, such as `to-spec`, `execute-task`, or `diagnose` |

Not sure where to start? Ask `workflow`.

## Install

Download the skill library, and link only two skills into your agent harness. Most skills stay
unlinked on purpose: every linked skill adds its description to each session's context, and too
many installed skills overwhelm the agent with skills you do not need. Everything else is read from
the download by path, when a step needs it.

Link these two, and no others to start with:

| Skill | Why it is always linked |
|---|---|
| `wk` | Every session that touches Plans, Epics, Tasks or Specs uses the `wk` CLI |
| `workflow` | The router: start here; it tells you what to run next |

Run from your project's root. Node.js and npm are required.

```sh
npx skills@1.7.2 add ~/workflow/skill-suites/suites/workflow --skill workflow --skill wk --agent codex claude-code
```

From GitHub (the published revision; local unpublished edits need the local command):

```sh
npx skills@1.7.2 add https://github.com/heyitsarpit/skill-suites/tree/main/suites/workflow --skill workflow --skill wk --agent codex claude-code
```

Replace `~/workflow/skill-suites` with your checkout's location. Remove an agent name to target only one.
Installing the skills does not install the [wk CLI](https://github.com/heyitsarpit/project-wiki); build it from
that repository, as [mesa-harness](https://github.com/heyitsarpit/mesa-harness) shows.

You may link other skills of your choosing and edit them; add `--skill NAME` for each. Common picks:

| Skill | Link it when |
|---|---|
| `build-a-loop` | You start long work and want an agent to run an Epic (the flagship entry point) |
| `collaboration` | You work through ideas, decisions and proposals with an agent while you are there |
| `to-epic` | You turn a Plan into an Epic with phases and Tasks |
| `playbook-plan` | You settle outcomes and decisions before building |
| `playbook-build` | You hand an agent a bounded build |
| `execute-task` | An agent implements one Task with its checks |
| `review` | You want findings on a diff or branch |
| `diagnose` | You are chasing a bug to its root cause |
| `interview` | Your intent is unclear and you want numbered question rounds |

## Set up and start

1. Create `wiki/config.json` in your project. `wk init` does not write it yet, so write
   it by hand: an ordered array of skill-library roots (absolute or repository-relative). A
   `skill:NAME` link resolves to the first root that has `NAME/SKILL.md`; list several libraries to
   search them in order.

   ```json
   { "skills": ["/home/you/workflow/skill-suites/suites/workflow"] }
   ```

2. Add this section to the project's agent instructions (`AGENTS.md`, or `CLAUDE.md` in Claude
   Code), so every agent reads and writes workflow records the same way. An agent installing the
   library does this step itself:

   ```markdown
   ## Workflow

   `wiki/` is this project's local wiki: the record of what we're building, why, and how. Read it
   before you plan or change code, and keep it current as you work.

   - **Plans** (`wiki/plans/`): what we're building and why. Goals, outcomes, and decisions with
     their reasons.
   - **Tasks** (`wiki/tasks/`): how we execute. Epics split into phases and Tasks, each with
     acceptance, gates and evidence. An Epic carries its own loop: how to run it, how often to review,
     when to stop.
   - **Specs** (`wiki/specs/`): the code's skeleton. Requirements, Invariants and tests that code
     is built from and checked against.

   How to use it:
   - Start with `wk status`, `wk agenda` and `wk next`. `wk show @id` reads any record.
   - Treat the records as the source of truth over chat history: when they disagree, follow the
     record and say so.
   - Write down what you decide as you go: a decision or result goes in a note or comment on its
     record (`wk edit @id --now --text "comment=…"`), with why and how to reverse it.
   - Change a record's scope only with the user's approval. Mark everything not yet approved as
     proposed.
   - Cite records rather than restating them: `@id`, `code:path#symbol`, `skill:name#heading`.
   - Every prose section is valid Markdown plus those links; lines are at most 120 characters. Run
     `wk format --write`, then `wk check`, before you finish.
   ```

3. Run `workflow` and describe what you want. It names the playbook for a small request. For
   long work the order is: `interview` if your intent is unclear, `playbook-plan` if there is no
   Plan, `to-epic` to write the Epic (its phases and Tasks, under `wiki/tasks/`), then
   `build-a-loop` to write the loop an agent runs. `build-a-loop` checks that order and
   recommends the missing step.
4. Run each playbook when you are ready. Each one stops at its endpoint and recommends the next.
   Commits, PRs, merges, and deploys happen only when you ask.

Agents read the lint, format and test commands from your project's own instruction files and
package files, and use the harness pair of models (Opus 5.5 and Haiku in Claude Code, Gemini 4 Neon
and Gemini 4 Hydrogen in Antigravity, Sol and Luna in Codex) unless you override them in a request
or in an Epic's `instructions`.

## Working principles

Optional: add working principles to your AGENTS.md or CLAUDE.md yourself. Each line names the package with the full
rules:

```markdown
## Working principles

- Design for verification: turn every material claim into something checkable before building it
  (`principle-design-for-verification`).
- Claim only what you checked: report what ran, on which revision, and what stayed unverified
  (`principle-claim-only-what-you-checked`).
- Fix root causes: reproduce, trace to the mechanism, and question the premise after two failed
  fixes (`principle-fix-root-causes`).
- Explain measurements: do not trust a number until you know what limits it
  (`principle-explain-measurements`).
- Design for performance: name the workload and budget when you design; reduce work first
  (`principle-design-for-performance`).
- Enforce with structure: turn a recurring mistake into a type, check, or lint
  (`principle-enforce-with-structure`).
- Make work rerunnable: script repeated edits, analyses, and checks (`principle-make-work-rerunnable`).
- Authority: commits, pushes, PRs, merges, deploys, and messages need an explicit request
  (`policy-authority`).
- Records: the Plan is the project's ADR (each decision with its reason); Specs own contracts;
  Tasks own work and evidence. Record the result, never the session (`policy-records`).
- Not sure what to run? Ask the `workflow` router.
```

## Update

Pull or re-download the library, and rerun the install command for the two linked skills. Running
Epics keep their pinned revision (`git -C <library repo> rev-parse --short HEAD`) until you approve
moving it. Do not combine an editable install with a plugin installation of the same skill library.

## Validate before shipping

Run from the repository root.

```sh
uv run --with pyyaml python scripts/validate-suite.py
python3 -m venv .venv
.venv/bin/python -m pip install -r requirements-dev.txt
.venv/bin/python scripts/check-install.py
```

The validator checks metadata, declared dependencies and links. `check-install.py` installs each suite into a
temporary project and proves both agents share the installed copies without modifying the source checkout. Both check
installation, not agent behavior; run trials with `eval` before claiming behavior.

## Credits

The main credit goes to [Poteto](https://x.com/poteto) and pstack. This project began with the
intent of forking Poteto's skills, whose engineering principles and procedures provided its
starting point. It evolved into a full rewrite around the wk CLI and project-wiki, with
verifiability at the core of building any project: define what correctness means, make it
checkable, and gather evidence throughout development.

[Matt Pocock's skills](https://github.com/mattpocock/skills) also informed the library's planning,
task decomposition, and approach to writing focused skills.
