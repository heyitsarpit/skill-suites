# Workflow suite design

This document is the source of truth for how the Workflow suite is built.
It replaces the earlier `outline.md`, which remains in Git history.

## The model

The user stays in the front seat. The user chooses what to run, or asks the router.
An agent runs one playbook or one skill to its stated endpoint, then stops.

| Kind      | Prefix        | What it is                                                  | Who reads it                       |
|-----------|---------------|-------------------------------------------------------------|------------------------------------|
| Router    | `workflow`    | Explains the suite and recommends what to run               | The user, when unsure what to run  |
| Roadmap   | `roadmap`     | Chooses and orders the playbooks and skills that fit a task | The user, or an agent given a task |
| Playbook  | `playbook-*`  | A unit of work you assign                                   | The user, or an agent given it     |
| Principle | `principle-*` | A belief that shapes judgment across all work               | Skills that declare it             |
| Policy    | `policy-*`    | The standard for one kind of work                           | Skills that declare it             |
| Skill     | none          | One method that produces a result                           | Playbooks, or the user directly    |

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
   work. It may suggest one as a next step.
3. **Declared dependencies.** A skill lists the principles and policies it applies in
   `metadata.applies`. A playbook lists the skills it runs in `metadata.uses`.
   The validator checks that every listed name exists.
4. **Hand over paths, not names.** Whoever delegates work passes the absolute path of each
   installed `SKILL.md` the worker needs, including its `applies`. Trials showed that name-only
   references fail in both Codex and Claude Code, and that a worker may find the wrong copy.
   `roadmap` is the exception: it reads the suite where it lives and pins the commit it used.
5. **State lives in records.** Plans, Tasks, and Specs carry results between steps. The Plan is
   the project's Architecture Decision Record (ADR); records hold what survives the session,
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
    listed package.

Greenfield work follows Plan → Specify → Build. Existing-code work enters through Fix,
Performance, Understand, and Ship. Both write to the same records. Users see playbooks by intent,
not by this split.

## Contents

| Kind              | Names                                                                                                                                                                                                                                                                                            |
|-------------------|--------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| Entry points      | `workflow`, `roadmap`                                                                                                                                                                                                                                                                            |
| Playbooks         | `playbook-prototype`, `playbook-plan`, `playbook-specify`, `playbook-build`, `playbook-fix`, `playbook-performance`, `playbook-reimagine`, `playbook-understand`, `playbook-ship`, `playbook-improve-skills`                                                                                     |
| Principles        | `principle-design-for-verification`, `principle-claim-only-what-you-checked`, `principle-design-for-performance`, `principle-fix-root-causes`, `principle-explain-measurements`, `principle-enforce-with-structure`, `principle-make-work-rerunnable`, `principle-truth-is-a-compilation-target` |
| Policies          | `policy-convergence`, `policy-code-composition`, `policy-code-correctness`, `policy-testing`, `policy-writing`, `policy-records`, `policy-delegation`, `policy-authority`                                                                                                                        |
| Plan and specify  | `interview`, `to-plan`, `to-task`, `to-spec`, `to-design`, `change-impact`, `prototype`                                                                                                                                                                                                          |
| Build and check   | `execute-task`, `check-task`, `check-spec`, `check-runtime`, `check-benchmark`, `review`                                                                                                                                                                                                         |
| Fix               | `diagnose`                                                                                                                                                                                                                                                                                       |
| Performance       | `performance`, `hillclimb`                                                                                                                                                                                                                                                                       |
| Reimagine         | `reimagine-speed`, `reimagine-altitude`, `reimagine-depth`, `reimagine-range`                                                                                                                                                                                                                    |
| Understand        | `explain-how`, `explain-why`, `catch-up`                                                                                                                                                                                                                                                         |
| Learn             | `reflect`, `eval`                                                                                                                                                                                                                                                                                |
| Setup and records | `setup-workflow`, `workflow-cli`                                                                                                                                                                                                                                                                 |

## Codex invocation policy

`workflow`, `roadmap`, and `playbook-*` allow implicit invocation, so Codex can route to them.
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
- **Route files.** Routes are replaced by roadmaps (`roadmap`). A route was a roadmap run by the
  owner one phase at a time.
- **Role and model tables.** The 31 `agent:*` roles and their model rows are gone. Four roles live
  in `policy-delegation`; models default to `inherit` in `setup-workflow`.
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
- **Retired packages.** `arena`, `issue-intake`, and `restate-goals` are deleted. Pause and
  worktree cleanup became references (`policy-delegation`, `playbook-ship`).

## Review every suite change

- Can a fresh reader tell what the package is, from its name and first lines?
- Does every skill work when read alone, with only its declared `applies`?
- Does every playbook state its endpoint and the records it reads and writes?
- Did a trial in both harnesses confirm changed behavior?
- Do lines stay within 100 characters, except tables?
