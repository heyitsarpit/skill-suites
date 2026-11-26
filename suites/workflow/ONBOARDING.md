# Start using Workflow

Link `workflow` and `wk` once, then ask `workflow` what to do. You do not need to learn the catalog.
Here, `workflow` names the router skill; in a terminal, `wk` names the separate CLI.

For work that needs several playbooks, or a long run an agent works through, there are two more
steps. An **Epic** is one record for the whole job: its phases, how each is verified, and how the
work is run. `to-epic` writes it from your Plan. The **loop** is the part of the Epic that says how
an orchestrator agent starts, resumes, reviews and stops the work; `build-a-loop` writes it into the
Epic. `build-a-loop` is the entry point for long work: it checks what is missing and recommends it.
`collaboration` is its companion for work you do with an agent while you are there: it puts
decisions to you in numbered rounds and keeps proposals, deferrals and open questions in `wiki/`.

Package names in records are written `skill:NAME`, such as `skill:to-epic`. It is a link to that
package, resolved through the `skills` array in `wiki/config.json`; `wk refs skill:NAME`
lists everything that links to it. In this guide, packages are named in backticks.

## Day one

1. Download the skill library and link only `workflow` and `wk`, with the command in the
   [README](README.md#install). Other skills are read from the download by path; link more only if
   you want them.
2. Create `wiki/config.json` with a `skills` array of skill-library roots, by hand
   (`wk init` does not write it yet), for example
   `{ "skills": ["/path/to/skills/suites/workflow"] }`. `skill:` links resolve through it.
3. Add the one-line records rule to the project's `AGENTS.md` (or `CLAUDE.md`), from the
   [README](README.md#set-up-and-start): record prose is valid Markdown plus workflow links, lines at
   most 120 characters. An agent setting up the library adds it itself.
4. In a terminal, run `wk --help` to confirm the CLI works.
5. Run `wk init` if the project has no records yet.
6. Run `wk status` to see the project's Epics, pending decisions and ready Tasks.
7. Tell `workflow`: "Use workflow. I want X." For long work, say: "Use build-a-loop. I want X."

## How it works

- **You drive.** You decide what runs. Each playbook stops at its endpoint and recommends the next.
  An approved Epic runs within the authority you signed off on and stops only at its stops.
- **Playbooks are what you assign,** to yourself or to an agent. They combine skills.
- **Skills are methods.** Each works on its own, applying the principles and policies it lists.
- **Records carry the state.** Plans, Epics, Tasks, and Specs pass results between steps, so a fresh
  session or subagent can pick up where another left off. An Epic holds the whole job: its phases,
  how each is verified, its loop, and its notes.
- **Evidence or it did not happen.** Results say what ran, on which revision, and what is still
  unverified.

## The ten playbooks

| Playbook                  | Use when you want to                                 | Stops at                                       |
|---------------------------|------------------------------------------------------|------------------------------------------------|
| `playbook-prototype`      | Settle a design that can't be checked right away     | A converged design, re-audited verification suites, decisions listed for the user's read |
| `playbook-reimagine`      | Find a much better approach before committing        | Researched options                             |
| `playbook-plan`           | Plan a feature, project, or idea                     | Approved Plan, drafted Tasks                   |
| `playbook-specify`        | Write module contracts for planned work              | Checked Specs, refined Tasks                   |
| `playbook-build`          | Build ready Tasks, or keep going until done          | Checked, uncommitted code                      |
| `playbook-fix`            | Fix something broken, or diagnose a symptom or trace | A cited cause, or a proven repair              |
| `playbook-performance`    | Make something faster, or climb toward a target      | A measured result                              |
| `playbook-understand`     | Learn how or why something works, or catch up        | A cited answer                                 |
| `playbook-ship`           | Review, open a PR, get it green, land it, clean up   | The stage you named                            |
| `playbook-improve-skills` | Learn from a session, or write or test a skill       | Approved, validated changes                    |

A single, bounded request goes straight to its playbook. New work usually runs
**Plan → Specify → Build → Ship**, with **Reimagine** before it when the direction is open and a **Performance** pass
when the Plan has budgets.

Long work has one order, and each step is needed only if it is missing:

1. `interview`, if your intent is unclear: it settles your decisions in numbered rounds.
2. `playbook-plan`, if the work has no adequate Plan.
3. `to-epic`, which writes the Epic, its phases and Tasks, from the Plan.
4. `build-a-loop`, which writes the loop into the Epic.

`build-a-loop` checks these in order and recommends the first missing step; `to-epic` expects a Plan.
Neither runs another step itself.

## Your first feature

Use these as separate turns:

1. > Use build-a-loop. I want to add search to this app.

   There is no Plan yet, so it recommends `playbook-plan` (or `interview` first if your intent is
   unclear) and stops.
2. > Run playbook-plan for search.

   Answer its questions and approve the Plan. It drafts Tasks and recommends `to-epic`.
3. > Use to-epic for the search Plan.

   It shows a one-page summary and waits for your OK, then writes the Epic and Tasks as `draft`.
   Phases are by class (non-verifiable, not readily verifiable, verifiable) and kind (ticket,
   feature, performance, verification-suite), such as a design ruling, then a verification suite,
   then the feature built against it.
4. > Use build-a-loop for the search Epic.

   It writes the loop into the draft Epic. You approve the Epic and its loop together; the Epic
   then becomes `active`.
5. > Run the loop in `wiki/tasks/<EPIC>/epic.task`

   An agent runs it until it reaches one of the stops (`build-a-loop`'s stop list plus the Epic's
   `stops`).

To run the phases by hand instead, skip the loop: run each playbook (for example
`playbook-specify`, then `playbook-build`) and ask "What's next?". `workflow` reads the Epic and its
Tasks and recommends the next step, such as opening a PR.

Name the endpoint you want. "Plan it" ends at the Plan. "Build it" does not include committing.
Say "stop" or "pause" to halt work with a recoverable checkpoint: the note goes in the Epic, or, for
work without an Epic, in the owning Task's comments.

## Records

The Plan is the project's Architecture Decision Record (ADR). It keeps each decision, its reason,
and its consequences for the life of the project. There is no separate ADR file.

| Record            | Question it answers                                                              |
|-------------------|----------------------------------------------------------------------------------|
| Plan (the ADR)    | What did we decide, why, and what does it cost?                                  |
| Plan outcomes     | What must work for the user?                                                     |
| Plan decisions    | Which approach did we choose, and why?                                           |
| Plan verification | What observations show the outcomes work?                                        |
| Epic              | What is the whole job, in which phases, how each is verified, how it is run, what happened (notes)? |
| Spec requirements | What behavior must this module provide?                                          |
| Spec invariants   | What must always hold for this module to be correct?                             |
| Tasks             | What bounded work is next, how is it accepted, and what evidence did it produce? |

Plans live in `wiki/plans/`, Epics and Tasks in `wiki/tasks/`; an Epic's loop lives in its
`epic.task` and its notes in `log.task` beside it.
Specs live under `wiki/specs/`; nothing outside the records folder is read.

## Decisions agents make

Agents may make small decisions while work goes on. Each is written where it applies as a tag,
`[decided: agent <role> <date>] ... Why: ... Reverse: ...`. Nothing waits for you to read them,
and `wk agenda` leaves them out; `wk agenda --decisions` lists them. To
overturn one, say what to change, and the agent reverses it as its `Reverse:` line says and
records your decision in its place.

## Skills you might call directly

| Area                | Skills                                                                                   |
|---------------------|------------------------------------------------------------------------------------------|
| Plan and specify    | `interview`, `to-plan`, `to-task`, `to-spec`, `to-design`, `change-impact`, `prototype`  |
| Build and check     | `execute-task`, `check-task`, `check-spec`, `check-runtime`, `check-benchmark`, `review` |
| Fix and performance | `diagnose`, `performance`, `hillclimb`                                                   |
| Explore             | `reimagine-speed`, `reimagine-altitude`, `reimagine-depth`, `reimagine-range`            |
| Understand          | `explain-how`, `explain-why`, `catch-up`                                                 |
| Learn               | `reflect`, `eval`                                                                        |
| Records             | `wk`, `compact-records`                                                                  |

Example: "Use `review` on this branch. Findings only."

## Principles and policies

These shape how every skill works. You rarely call them directly.

- **Principles:** `principle-design-for-verification`, `principle-claim-only-what-you-checked`,
  `principle-design-for-performance`, `principle-fix-root-causes`,
  `principle-explain-measurements`, `principle-enforce-with-structure`,
  `principle-make-work-rerunnable`, `principle-truth-is-a-compilation-target`.
- **Policies:** `policy-authority`, `policy-convergence`, `policy-testing`, `policy-verification`,
  `policy-delegation`, `policy-code-composition`, `policy-module-composition`, `policy-code-correctness`,
  `policy-records`, `policy-writing`.
- `policy-verification` says how to choose, build, prove and maintain verification suites.
- `policy-delegation` picks models by harness: Opus 5.5 and Haiku on Claude Code, Gemini 4 Neon and
  Gemini 4 Hydrogen on Antigravity, Sol and Luna on Codex. Override them in your request or in an
  Epic's `instructions`.

## When something is missing

For a missing skill, check that `wiki/config.json`'s `skills` array points at the library
download. When `wk check` reports dangling `skill:` links, fix that array. For lint and
test commands, agents read your project's instruction and package files. For unclear scope, ask
`workflow`. For inherited work, run `playbook-understand` to catch up first.
