# Workflow skill library design

This document is the source of truth for how the Workflow skill library is built. In the library,
"suite" always means a set of tests or other checks; the repository's `suites/` folder is
packaging.
It replaces the earlier `outline.md`, which remains in Git history.

## The model

The user stays in the front seat. The user chooses what to run, or asks the router.
An agent runs one playbook or one skill to its stated endpoint, then stops.

| Kind      | Prefix        | What it is                                                                     | Who reads it                       |
|-----------|---------------|--------------------------------------------------------------------------------|------------------------------------|
| Router    | `workflow`    | Explains the library and recommends what to run                                | The user, when unsure what to run  |
| Loop      | `to-loop`     | Entry point for long work: recommends the missing step, then writes the loop   | The user, for long work            |
| Epic      | `to-epic`     | Writes the Epic from a Plan: phases and Tasks drawn from playbooks and skills  | The user, or an agent given a task |
| Playbook  | `playbook-*`  | A unit of work you assign                                                      | The user, or an agent given it     |
| Principle | `principle-*` | A belief that shapes judgment across all work                                  | Skills that declare it             |
| Policy    | `policy-*`    | The standard for one kind of work                                              | Skills that declare it             |
| Skill     | none          | One method that produces a result                                              | Playbooks, or the user directly    |

- A **principle** applies across many kinds of work, fits in one sentence, and has a trigger.
  It produces nothing by itself.
- A **policy** is the standard for one surface: code, tests, prose, records, delegation, authority.
  It may still need judgment.
- A **skill** is a method with inputs, steps, and a result.
- A **playbook** combines skills into one assignment with an endpoint.

## Rules

1. **Front seat.** Every playbook states its endpoint and stops there. The user decides what runs
   next. Commits, pushes, PRs, merges, and deploys need the user's explicit request.
2. **One hop.** Playbooks combine skills. A skill never requires another procedure skill to
   work. It may suggest one as a next step. Exception: skill:to-epic writes Tasks through
   skill:to-task, and an Epic's loop names skill:to-epic and skill:to-task for added work.
3. **Declared dependencies.** A skill lists the principles and policies it applies in
   `metadata.applies`. A playbook lists the skills it runs in `metadata.uses`.
   The validator checks that every listed name exists.
4. **Hand over paths, not names.** Whoever delegates work passes the absolute path of each
   installed `SKILL.md` the worker needs, including its `applies`. Trials showed that name-only
   references fail in both Codex and Claude Code, and that a worker may find the wrong copy.
   skill:to-epic and skill:to-loop are the exception: they read the library where it lives and pin
   the revision they used.
5. **State lives in records.** Plans, Epics, Tasks, and Specs carry results between steps. The
   Plan is the project's Architecture Decision Record (ADR); records hold what survives the session,
   never the conversation (`policy-records`, `policy-writing`).
   A fresh session or subagent reads its inputs from records, not from chat history.
6. **Readable cold.** A `SKILL.md` holds its whole method. References hold optional depth:
   examples, catalogs, language guides. Write plain, direct instructions.
7. **One owner per method.** Each rule's full method lives in one package. Others may state its
   essence in a line, but never restate the method. For example,
   `principle-claim-only-what-you-checked` owns the reporting rules.
8. **Two harnesses.** Correctness never depends on a feature only one harness has.
   `agents/openai.yaml` settings are an optimization.
9. **Trials prove behavior.** The validator proves structure. Behavior changes need a small trial
   in Codex and Claude Code before we claim they work.
10. **Retired packages are deleted.** Git history keeps their text, and the validator rejects
    references to their names.
11. **Inline the essence, link for the method.** A reference first says, in one line, what to do
    here and why, so the skill reads whole without opening another. Name a package in backticks
    only when the step needs its full method; the reader opens it on demand. List a package in
    `metadata.applies` only when the skill follows it on every run, because delegation loads every
    listed package. `metadata.applies` names principles and policies only.
12. **Name packages in prose as `skill:NAME`** (for example skill:policy-testing) in new and
    rewritten text, and in every record a skill writes. In a project's records it is a link: the
    workflow CLI resolves it through the ordered skills roots in `workflow/config.json`, which
    `setup-workflow` writes, and `skill:NAME#heading-slug` links a heading. Here the validator
    checks that each name exists and is not retired. Older text still names packages in
    backticks; both forms are accepted.

Long work has one entry order, each step only if it is missing: skill:interview (the user's intent
is unclear), skill:playbook-plan (there is no adequate Plan), skill:to-epic (writes the Epic from
the Plan), then skill:to-loop (writes the loop). skill:to-loop checks them in that order and
recommends the first missing one; it suggests the next step and stops (rule 2), never running
another procedure skill. skill:playbook-plan's endpoint recommends skill:to-epic next, and
skill:to-epic expects a Plan.

Greenfield work follows Plan → Specify → Build. Existing-code work enters through Fix,
Performance, Understand, and Ship. Both write to the same records. Users see playbooks by intent,
not by this split.

## Contents

| Kind              | Names                                                                                                                                                                                                                                                                                            |
|-------------------|--------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| Entry points      | `workflow`, `to-epic`, `to-loop`                                                                                                                                                                                                                                                                 |
| Playbooks         | `playbook-prototype`, `playbook-plan`, `playbook-specify`, `playbook-build`, `playbook-fix`, `playbook-performance`, `playbook-reimagine`, `playbook-understand`, `playbook-ship`, `playbook-improve-skills`                                                                                     |
| Principles        | `principle-design-for-verification`, `principle-claim-only-what-you-checked`, `principle-design-for-performance`, `principle-fix-root-causes`, `principle-explain-measurements`, `principle-enforce-with-structure`, `principle-make-work-rerunnable`, `principle-truth-is-a-compilation-target` |
| Policies          | `policy-authority`, `policy-convergence`, `policy-testing`, `policy-verification`, `policy-delegation`, `policy-code-composition`, `policy-code-correctness`, `policy-records`, `policy-writing` |
| Plan and specify  | `interview`, `to-plan`, `to-task`, `to-spec`, `to-design`, `change-impact`, `prototype`                                                                                                                                                                                                          |
| Build and check   | `execute-task`, `check-task`, `check-spec`, `check-runtime`, `check-benchmark`, `review`                                                                                                                                                                                                         |
| Fix and performance | `diagnose`, `performance`, `hillclimb` |
| Explore           | `reimagine-speed`, `reimagine-altitude`, `reimagine-depth`, `reimagine-range` |
| Understand        | `explain-how`, `explain-why`, `catch-up`                                                                                                                                                                                                                                                         |
| Learn             | `reflect`, `eval`                                                                                                                                                                                                                                                                                |
| Setup and records | `setup-workflow`, `workflow-cli` |

## Codex invocation policy

`workflow`, `to-epic`, `to-loop`, and `playbook-*` allow implicit invocation, so Codex can route
to them.
Every other package sets `allow_implicit_invocation: false` to keep Codex's skill list short.
This does not affect correctness: delegated work receives paths (rule 4).
Claude Code ignores `agents/openai.yaml`.

## Rewriting skills safely

Sort each change by risk before making it.

| Change                          | Method                                                                        |
|---------------------------------|-------------------------------------------------------------------------------|
| Rename, move, reference updates | Script it, then run the validator                                             |
| Merge skills                    | Move source text verbatim under headings first; rewrite in a later commit     |
| Rewrite                         | Inventory every obligation first; account for each as kept, moved, or dropped |

For a rewrite, number every rule, step, exception, example, and qualifier in the source. After
rewriting, mark each item kept (where), moved (to which package), or dropped (why). An independent
checker compares the inventory with the new text. Keep the inventory in a scratch file or the PR
description; it is not committed.

## Decisions from the 2026-10 restructure

These were removed on purpose. An inventory check should mark them dropped, not missing.

- **Orchestrator persona.** `workflow` no longer owns the conversation, relays question rounds, or
  dispatches work. It explains and routes.
- **Route files.** Routes were replaced by roadmaps, which the 2026-11 split replaced in turn (see
  below). A route was a roadmap run by the user one phase at a time.
- **Role and model tables.** The 31 `agent:*` roles and their model rows are gone. Four roles and
  the lead and sidecar tiers live in skill:policy-delegation; `setup-workflow` records overrides.
- **Grant vocabulary.** "Combined grants", "reserved gates", and similar terms are replaced by
  `policy-authority` and each playbook's stated endpoint.
- **Name-only skill loading.** "Invoke by registered name" is replaced by path handoff (rule 4).
- **Skill-to-skill requirements.** Links such as "use deepen to propose a stronger brief" inside
  skills are dropped or turned into suggestions (rule 2). Playbooks combine skills.
- **Personal mode skills.** `automate-me` wrote a personal mode skill. Preferences now go to the
  ambient block in AGENTS.md or CLAUDE.md through `reflect`'s preferences lens, because that block
  is always loaded.
- **Eval ceremony.** Separate designer, setup owner, judge, checker, and synthesizer roles are
  replaced by one trial method; independence and blinding rules stay.
- **Retired packages.** `arena`, `issue-intake`, `restate-goals` and `roadmap` are deleted;
  `roadmap` was split into skill:to-epic and skill:to-loop (see the 2026-11 split). Pause and
  worktree cleanup became references (the pause rule is now in skill:policy-delegation#pause, and
  worktree cleanup is `playbook-ship`'s). `policy-delegation` was deleted too, and returned slim
  (see the 2026-11 split).

## Decisions from the 2026-11 split

From the accepted proposal `design/to-epic-proposal.md` in the spec-lang repository.

- **The roadmap package became two.** skill:to-epic writes the task list (the Epic, its phases and
  its Tasks, every Task through skill:to-task); skill:to-loop writes the loop into the Epic file and
  runs nothing. `roadmap.md`, `progress.md` and `workflow/roadmaps/` are gone: the queue and the
  checklist are derived by the workflow CLI, and the history is the Epic's notes.
- **The loop is self-describing.** An orchestrator is pointed at the Epic file and follows its
  `run`; there is no runner skill. The run rules live once, in skill:to-loop#rules, as defaults;
  the Epic's `run` holds only the start and resume procedure and links the rules (with
  skill:policy-delegation and skill:policy-verification) at the revision its `skill` field pins.
  The Epic's `instructions` hold this project's overrides, each with its source (decided by the
  user, 2026-11-09, superseding an earlier decision that each Epic copy the rules).
- **One Terms list** (decided by the user, 2026-11-09). The shared terms live in
  skill:to-epic#terms; skill:to-loop links them and repeats only the few it needs to read alone,
  word for word, which the validator checks (`TERM_COPIES` in `scripts/validate-suite.py`).
- **Decisions have one convention** (decided by the user, 2026-11-09): skill:policy-records's
  `Decision (agent|user, <date>)` with `Why`, `Reverse` and `User's read`, replacing the
  `agent-proposed:` marker. skill:policy-records also describes the Epic record.
- **Small public API changes are the orchestrator's** (decided by the user, 2026-11-09): a flag, a
  default, a member name, placement, noted for the user's read. Public entry-point names, new
  concepts and large changes stay the user's (skill:policy-authority).
- **The delegation policy came back, slim** (decided by the user, 2026-11-09, superseding an
  earlier decision to fold it into skill:to-loop). skill:policy-delegation holds the models by
  agent harness and the lead and sidecar behaviour for coding and for reviews, mostly as tables,
  with three one-line rules for briefs, parallel slices and pause, and no references folder.
  skill:to-loop
  keeps only loop-specific rules: cadence, cron, stops, notes, starting and resuming, mid-run
  instructions, and done states. Skills that delegate apply skill:policy-delegation.
- **Verification suites have one procedure** (decided by the user, 2026-11-09).
  skill:policy-verification says how to choose, build, prove and maintain verification suites,
  including the survey before new code is built against them;
  skill:principle-design-for-verification stays the why (a verification target is the condition,
  a suite the executable check), and skill:policy-testing how to write and audit tests.
  policy-testing is the authority on which tests count; policy-verification lists no unit tests.
- **Phases have three classes** (decided by the user, 2026-11-09): verifiable, not readily
  verifiable (split into a verification suite, then the work), and non-verifiable. Small tickets,
  features and performance are kinds of verifiable work. The roadmap conversion moved out of
  skill:to-epic into
  a one-off migration note in skill:setup-workflow.
- **Models by harness.** Leads and sidecars: Opus and Haiku in Claude Code, Sol and Luna in Codex;
  the orchestrator detects the harness, tells the user, and writes the pair into the Epic. The
  pair applies by default; only the user's explicit choice overrides it.

## Review every change to the library

- Can a fresh reader tell what the package is, from its name and first lines?
- Does every skill work when read alone, with only its declared `applies`?
- Does every playbook state its endpoint and the records it reads and writes?
- Did a trial in both harnesses confirm changed behavior?
- Do lines stay within 100 characters, except tables?
