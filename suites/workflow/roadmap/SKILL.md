---
name: roadmap
description: >-
  From the owner's description of a task, choose and order the playbooks and skills in this suite
  that fit it, with the policies and principles they bring, so the thing gets built correctly.
  Writes that sequence as a roadmap: phases, how each is checked, when it is done, and where it
  stops for the owner, run by an agent or by the owner one phase at a time. Use for a task that
  needs more than one playbook or a long run; built for long work such as a prototype taken to
  production. Does no work toward the goal.
metadata:
  kind: procedure
  applies: [principle-design-for-verification, policy-authority, policy-records]
---

# Roadmap

## What a roadmap is for

The owner describes a task. A roadmap strings together the playbooks and skills that fit it best,
in order, so the thing gets built correctly. Each package brings the policies and principles it
applies, so choosing a playbook also chooses how its work is checked.

Choosing is the core of this skill. The five classes in section 1 are how you choose: they sort
each phase of the work by how its result can be checked, and each class names the packages that
fit it. The rest of the roadmap says how the chosen sequence runs: what one iteration does, when
a phase is done, when to stop for the owner, and who runs it (an agent until a stop, or the owner
one phase at a time). You write the roadmap. You do none of the work.

A task description alone is not enough for long work. Given only a goal, an agent picks its own
methods and checks, judges its own result, and decides for itself when it is done. Long runs then
fail in familiar ways: the wrong method for the kind of work, done declared early, a check weakened
until it passes, the wrong thing built well, or the budget spent and reported as success. A
roadmap settles those in writing, and the owner approves it, before any work starts.

## Why this suite

The suite is a library of methods for exactly those weak points: checks by someone other than the
author (`check-task`, `review`), test suites that must fail on a wrong implementation
(`policy-testing`), redesign from all findings at once (`policy-convergence`), measurements that
mean what they claim (`check-benchmark`), records a fresh context can continue from
(`policy-records`), and what an agent may do without asking (`policy-authority`).

Pointing an agent at the suite folder works, but the agent chooses again every session and nobody
checks the choice. A roadmap makes the choice once, gets the owner's approval, and hands every fresh
context the same loop.

The suite is read once, by you, while you design the roadmap. It need not be installed: `<suite>`
is the folder that holds this skill's folder, and every package is at `<suite>/NAME/SKILL.md`.
Each class below names the packages that fit it; for anything they miss, read the `name` and
`description` of the packages beside this one. Read the `SKILL.md` of each package you choose,
then write what the runner needs from it into the roadmap. The runner never opens the suite.

## 1. Choose a class for each phase

Split the goal into phases. Each phase belongs to exactly one class, chosen by how its result can
be checked. Ask these in order; the first yes decides:

1. Is it one bounded change with clear acceptance? **Small ticket.**
2. Does done mean a number on a named workload, measured by a benchmark suite?
   **Performance work.**
3. Can a test suite that exists, or that follows directly from agreed requirements and Specs,
   settle done? **Readily verifiable goal.**
4. Could checks settle it, but only a conformance suite (and a benchmark suite when cost matters)
   that must first be grown and audited, because correctness shows only under many conditions?
   **Not readily verifiable goal.**
5. Can only a person judge it? **Not verifiable goal.**

**Small ticket.** A bug, a flag, a config change, one Task.
- Verified by: the Task's acceptance, checked by an agent that did not write the code
  (`check-task`), and the project's test suite, including a regression test for a fixed bug.
- One iteration: implement, check independently, repair.
- Done when: acceptance passes at the final revision.
- Stops for the owner: at the end.
- Draw from: `playbook-build` (`playbook-fix` when something is broken), `to-task`, `execute-task`,
  `check-task`.

**Performance work.** Faster or lighter against a named workload and budget.
- Verified by: a benchmark suite run for the baseline and the final revision under the same
  conditions, checked by someone other than the author (`check-benchmark`), with the test suite
  still green so every promised behavior holds.
- One iteration: one isolated change, measured against the accepted baseline. Keep it only if the
  checked comparison shows a gain.
- Done when: the target is met with no regression.
- Stops for the owner: after the checked baseline, to agree the target (unless already agreed),
  and at the end.
- Draw from: `playbook-performance`, `performance`, `hillclimb`, `check-benchmark`,
  `principle-explain-measurements`; `reimagine-speed` when the target is ambitious.

**Readily verifiable goal.** Tasks with acceptance, Specs with tests, an existing test suite or
audited conformance suite that must stay green. Examples: a planned feature, a port, production code
built against an audited suite.
- Verified by: each Task's acceptance checked independently, the test suite (and conformance
  suite, if one exists) at the assembled revision, behavior on the real interface
  (`check-runtime`), and every required Plan Verification target.
- One iteration: the next ready Task in dependency order: build, check independently, repair.
  Make one narrow path work end to end before building broadly.
- Done when: every required target passes at the final revision.
- Stops for the owner: at the end, and at decisions only the owner can make, such as a product
  choice or a changed Spec guarantee.
- Draw from: `playbook-build` (with its long-runs reference), `playbook-specify` when contracts are
  missing, `execute-task`, `check-task`, `check-runtime`, `review`, `diagnose`.

**Not readily verifiable goal.** Correctness shows only under many conditions, and no check
covers it yet. Examples: a runtime, a protocol, a sync engine, a scheduler, a compiler pass.
- Verified by: a conformance suite (and a benchmark suite when cost matters) grown alongside the
  work, audited to show each check fails on a deliberately wrong implementation; an independent
  review every round.
- One iteration: one round. Build a throwaway version, run the suites, get an independent review,
  then gather the findings by root cause before the next round's code.
- Done when: the open design questions are answered, the suites pass, the re-audit passes, and
  the guarantees are recorded in Specs.
- Stops for the owner: before the first round (settle decisions and which calls the agent may
  make), when the suite first passes its audit (it now defines correct, so the owner confirms it
  tests the right thing), and at the end with one page for the owner's read.
- Draw from: `playbook-prototype`, `prototype`, `review`, `policy-convergence`, `policy-testing`,
  `check-benchmark`, `to-spec`, `to-design`, `principle-truth-is-a-compilation-target`.

**Not verifiable goal.** Only a person can judge it: an API's shape, naming, documentation,
product direction, a skill's wording.
- Verified by: the owner's judgment against criteria written before the first draft. Independent
  reviews are advice.
- One iteration: draft or redesign a proposal, get an independent review, gather its findings,
  then put the open choices to the owner as numbered questions with before-and-after examples.
- Done when: the owner accepts, and the decision is recorded in the Plan.
- Stops for the owner: every iteration.
- Draw from: `interview`, `playbook-reimagine`, `playbook-plan`, `policy-convergence`, `review`,
  `policy-writing`; `eval` when the subject is a skill or prompt.

### Move work toward a class that checks more

Where a check can be built, plan a phase that builds it (`principle-design-for-verification`).
A not readily verifiable goal becomes readily verifiable once its suite is built and passes its
audit. Part of a not verifiable goal becomes checkable when a criterion turns into a test, such as
a cold read, examples that compile, or an `eval` trial. A readily verifiable phase becomes small
tickets once it is split into Tasks. Make each such move its own phase, done when the new check
exists and has passed its audit.

A runtime prototype taken to production, for example:

1. API direction, not verifiable: done when the owner accepts the Plan.
2. Prototype rounds, not readily verifiable: done when the suites pass their re-audit.
3. Production build, readily verifiable: built against the audited suite.
4. Budgets, performance work: done when the Plan's budgets are met.
5. Ship, small ticket: as far as the owner asks (`playbook-ship`).

## 2. Write the roadmap

Use [the template](references/template.md). Write both files to `workflow/roadmaps/<name>/`
(`policy-writing`).

1. **Read.** Look up facts yourself instead of asking: the request, existing Plans, Tasks, Specs,
   and roadmaps, the code where it matters, and the `SKILL.md` of every package you will name.
2. **Choose and order.** Split the goal into phases, give each a class, and choose the
   playbooks and skills that fit it, in the order they run. Drop a package that the phase does
   not need, and add one the class list misses if the task calls for it. Write into the phase
   what the runner needs from each: what to do, how to check it, and why. Never send the runner
   to a package; every step must be doable from the roadmap alone.
3. **Name the likely misfire.** For each phase, say how it could succeed at the wrong thing, and
   which check catches it. A prototype passes a suite too lenient to fail: caught by the audit
   with deliberately wrong implementations. A speedup skipped work: caught by `check-benchmark`
   comparing the work done. A feature passes tests that only mock its boundary: caught by
   `check-runtime` on the real interface. A proposal answers the brief but not the need: caught by
   the owner's criteria, written first.
4. **Write the authority.** By default the runner may read, edit within the phase's scope, run
   checks, repair its own defects, and update records. List what else it may do, such as starting
   the next phase, committing to a named branch, or starting subagents (`policy-authority`). Once
   the owner approves the roadmap, this list is the owner's explicit request for those actions.
   Everything not listed still needs the owner.
5. **Set the budget.** Rounds, time, and usage, per phase and in total, and the pace at which
   to spend it. Running out is a stop, not success.
6. **Name the agents** if the runner will start others: who builds and who reviews, the model and
   effort for each, how many run at once, a time cap per agent with a mid-run review at the cap,
   and how the runner notices a stalled agent (`policy-delegation`). Write these as values for
   this roadmap, not rules.
7. **Name the runner.** An agent, which runs until a stop. Or the owner, one phase at a time; then
   each phase gets a ready-to-paste instruction.
8. **Mark decisions.** Every decision about the run is confirmed (the owner said so, with where
   and when) or proposed. Product decisions go to the Plan, not here.
9. **Record the source.** Note the suite commit you built from (`git -C <suite> rev-parse HEAD`),
   so a later reader knows which version of the methods the roadmap carries.
10. **Check it cold.** Give a fresh agent only `roadmap.md`. It must say what it does first, how
    it judges a result, when it stops, and what it may not do. Fix whatever it got wrong.
11. **Get approval.** Present the roadmap with its proposed decisions as numbered questions. Mark
    it approved only when the owner says so. A runner never starts an unapproved roadmap.

## 3. Runner rules

Every roadmap carries these rules unchanged. They bind whoever runs it, agent or owner.

1. **Reread every iteration.** Start each iteration by reading `roadmap.md`, `progress.md`, and
   the records the phase names. Trust the files, not memory, so a fresh context loses nothing.
2. **Run only an approved roadmap.**
3. **Write only `progress.md` of the two roadmap files.** It holds the run's state: phase,
   iteration, revision, verdicts, budget used, next action, and what the run waits on. Results go
   to the project's Plans, Tasks, and Specs.
4. **Never edit `roadmap.md` or change a phase's class.** If the roadmap looks wrong (the wrong
   class, a check that cannot be built, the named misfire happening), stop and write the proposed
   change in `progress.md`.
5. **Never weaken a check to pass it.** An expected result changes only for a specific reason,
   logged in the record that owns it. Relaxing a check, target, or budget needs the owner.
6. **Audit before done.** A phase is done only when an agent that did not do the work checks its
   done condition against the evidence, in a fresh context, and passes it. Self-checks do not
   count.
7. **Act within authority.** Read, edit within the phase's scope, run checks, repair your own
   defects, and update records. Do anything else, such as committing, pushing, deleting work you
   did not create, or widening scope, only if the Authority section lists it.
8. **Stop** when a phase is done and the next is not authorized, at a stop for the owner, when
   the budget runs out (report it as not done, with the gap), when a decision is the owner's, when
   the roadmap looks wrong, when passing would mean weakening a check, or when the owner says
   stop. Record the state and the first resume action in `progress.md`.
9. **Claim only what you checked:** what ran, on which revision, and what is still unverified.
10. **Brief agents fully.** An agent you start gets a brief that stands alone: its goal, the steps
    and checks it needs copied from the roadmap, its write scope, its budget, and what to return.
    Follow the Agents section for models, limits, time caps, and stall checks.

## Return

Return the roadmap's path, the phases with their classes, the proposed decisions waiting on the
owner, and the cold-read result. Then stop. You do not start the run.
