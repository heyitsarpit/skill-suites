---
name: roadmap
description: >-
  From the user's description of a task, choose and order the playbooks and skills in this suite
  that fit it, with the policies and principles they bring, so the thing gets built correctly.
  Shows the user a high-level shape first and writes the roadmap only from the confirmed shape:
  phases, how each is checked, when it is done, and where it stops for the user, run by an agent
  or by the user one phase at a time. Use for a task that needs more than one playbook or a long
  run; built for long work such as a prototype taken to production. Does no work toward the goal.
metadata:
  kind: procedure
  applies: [principle-design-for-verification, policy-authority, policy-records, policy-writing]
---

# Roadmap

## What a roadmap is for

The user describes a task. A roadmap strings together the playbooks and skills that fit it best,
in order, so the thing gets built correctly. Each package brings the policies and principles it
applies, so choosing a playbook also chooses how its work is checked.

Choosing is the core of this skill. The five classes in section 1 are how you choose: they sort
each phase of the work by how its result can be checked, and each class names the packages that
fit it. The rest of the roadmap says how the chosen sequence runs: what one iteration does, when
a phase is done, when to stop for the user, and who runs it (an agent until a stop, or the user
one phase at a time). You write the roadmap. You do none of the work.

A task description alone is not enough for long work. Given only a goal, an agent picks its own
methods and checks, judges its own result, and decides for itself when it is done. Long runs then
fail in familiar ways: the wrong method for the kind of work, done declared early, a check weakened
until it passes, the wrong thing built well, a failure patched one step at a time without end, a
review that never happens, or the budget spent and reported as success. A roadmap settles those in
writing, and the user approves it, before any work starts.

## Why this suite

The suite is a library of methods for exactly those weak points: checks by someone other than the
author (`check-task`, `review`), test suites that must fail on a wrong implementation
(`policy-testing`), redesign from all findings at once (`policy-convergence`), measurements that
mean what they claim (`check-benchmark`), records a fresh context can continue from
(`policy-records`), what an agent may do without asking (`policy-authority`), and how to run
other agents (`policy-delegation`).

Pointing an agent at the suite folder works, but the agent chooses again every session and nobody
checks the choice. A roadmap makes the choice once, gets the user's approval, and hands every
fresh context the same loop.

The suite is read once, by you, while you design the roadmap. It need not be installed: `<suite>`
is the folder that holds this skill's folder, and every package is at `<suite>/NAME/SKILL.md`.
Each class below names the packages that fit it; for anything they miss, read the `name` and
`description` of the packages beside this one. Read the `SKILL.md` of each package you choose,
then write what the runner needs from it into the roadmap: the trigger, the method's essence in a
line or two, and the package's path pinned to the suite commit. The runner opens a pinned package
only when its trigger fires, such as `policy-convergence` when the failure ledger says to converge.
Don't copy a whole method into the roadmap; a copy drifts from its source.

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
5. Can only a ruling against written criteria settle it, by an agent or by the user?
   **Judgment goal.**

A class says how a phase is checked. It does not choose a playbook by itself: the same class can be
met in production code or in a throwaway build, and the user's constraints decide which.

**Small ticket.** A bug, a flag, a config change, one Task.
- Verified by: the Task's acceptance, checked by an agent that did not write the code
  (`check-task`), and the project's test suite, including a regression test for a fixed bug.
- One iteration: implement, check independently, repair.
- Done when: acceptance passes at the final revision.
- Stops for the user: at the end.
- Draw from: `playbook-build` (`playbook-fix` when something is broken), `to-task`, `execute-task`,
  `check-task`.

**Performance work.** Faster or lighter against a named workload and budget.
- Verified by: a benchmark suite run for the baseline and the final revision under the same
  conditions, checked by someone other than the author (`check-benchmark`), with the test suite
  still green so every promised behavior holds.
- One iteration: one isolated change, measured against the accepted baseline. Keep it only if the
  checked comparison shows a gain.
- Done when: the target is met with no regression.
- Stops for the user: after the checked baseline, to agree the target (unless already agreed),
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
- Stops for the user: at the end, at decisions only the user can make, such as a product choice,
  and at a guarantee change (below).
- Draw from: `playbook-build` (with its long-runs reference), `playbook-specify` when contracts are
  missing, `execute-task`, `check-task`, `check-runtime`, `review`, `diagnose`.

**Not readily verifiable goal.** Correctness shows only under many conditions, and no check
covers it yet. Examples: a runtime, a protocol, a sync engine, a scheduler, a compiler pass.
- Verified by: a conformance suite (and a benchmark suite when cost matters) grown alongside the
  work, audited to show each check fails on a deliberately wrong implementation; an independent
  review every round.
- One iteration: one round. Grow the suite, build against it, run the suites, get an independent
  review, then gather the findings by root cause before the next round's code.
- Where the work lives: in production code, with the suite growing inside it and convergence
  between rounds. A throwaway build (`playbook-prototype`) is a choice the user makes. Use it only
  when the user asks for it, or when no prototype evidence exists and the user agrees. Reuse
  prototype evidence that still holds.
- Done when: the open design questions are answered, the suites pass, the re-audit passes, and
  the guarantees are recorded in Specs.
- Guarantee map: when the suite first passes its audit, it defines correct, so the runner writes
  one table for the judge: one row per guarantee, the checks that cover it, the lie that breaks
  it, and its audit state. The judge reads the map, never the tests.
- Stops for the user: before the first round (settle decisions and which calls the agent may
  make), the guarantee map if it adds or changes a public guarantee (otherwise it is a review),
  and at the end with one page for the user's read.
- Draw from: `policy-convergence`, `policy-testing`, `review`, `check-benchmark`, `to-spec`,
  `to-design`, `principle-truth-is-a-compilation-target`; `playbook-prototype` and `prototype`
  only for a throwaway build the user chose.

**Judgment goal.** No check settles it; a ruling does: an API's shape, naming, documentation,
product direction, a skill's wording. The ruling may belong to an agent or to the user.
- Decisions, named up front: list each decision the phase must settle, with the question, the
  recommended answer and its reason, the judge (agent or user), and how reversible it is. The
  judge is the user when the decision is a public name or API shape, a guarantee, scope or budget,
  or touches a preference the user has stated; otherwise it is a reviewing agent that did not
  write the draft. The runner proposes every label; the user confirms the labels once per phase,
  before its first iteration, and may move any decision to either judge. A decision found during
  the phase is labelled by the same rule: a user label blocks, an agent label goes to the review
  queue.
- Criteria: the runner drafts them before the first draft; the decision's judge approves them.
  They live in the proposal file beside the draft.
- Verified by: the judge's ruling against the approved criteria. Independent reviews are advice.
- One iteration: draft or redesign a proposal, get an independent review, gather its findings,
  then put each open decision to its judge: user decisions as numbered questions with
  before-and-after examples, batched into one round; agent decisions ruled by the reviewing agent,
  with reasons, into the review queue.
- Done when: every decision has a ruling from its judge, and each is recorded in the Plan.
- Stops for the user: the label round, and each round of user-judged decisions. Agent-judged
  rulings are reviews.
- Draw from: `interview`, `playbook-reimagine`, `playbook-plan`, `policy-convergence`, `review`,
  `policy-writing`; `eval` when the subject is a skill or prompt.

### Move work toward a class that checks more

Where a check can be built, plan a phase that builds it (`principle-design-for-verification`).
A not readily verifiable goal becomes readily verifiable once its suite is built and passes its
audit. Part of a judgment goal becomes checkable when a criterion turns into a test, such as
a cold read, examples that compile, or an `eval` trial. A readily verifiable phase becomes small
tickets once it is split into Tasks. Make each such move its own phase, done when the new check
exists and has passed its audit.

### Move a part back when its check is wrong

Work can also move the other way. When a readily verifiable phase finds that its suite is wrong (a
check that passes a wrong implementation, or fails a right one), only that part goes back to the
not readily verifiable rules: fix the suite, re-audit it, then resume the part. The rest of the
phase continues. This is not "the roadmap looks wrong"; the phase's class stays.

A **guarantee change** is one event, whichever phase finds it: a finding, a fix, or a design that
adds, drops or changes a guarantee recorded in a Spec. It always blocks on the user, and the
affected part goes back to the not readily verifiable rules until its suite is changed and
re-audited.

A runtime taken to production, for example:

1. API direction, judgment goal: done when every decision has its judge's ruling, recorded in
   the Plan.
2. Suite and core, not readily verifiable: the suite grows with the production code, with
   convergence between rounds. Prototype rounds only if the user asks for them or no prototype
   evidence exists. Done when the suites pass their re-audit.
3. Production features, readily verifiable: built against the audited suite.
4. Budgets, performance work: done when the Plan's budgets are met.
5. Ship, small ticket: as far as the user asks (`playbook-ship`).

## 2. Write the roadmap

Use [the template](references/template.md). Write both files to `workflow/roadmaps/<name>/`
(`policy-writing`).

1. **Read.** Look up facts yourself instead of asking: the request, existing Plans, Tasks, Specs,
   and roadmaps, the code where it matters, and the `SKILL.md` of every package you will name.
   Also read the user's standing rules: AGENTS.md, CLAUDE.md, any memory or handoff files, and
   the latest progress notes. Collect every constraint the user has set, with its source, date,
   and scope; a constraint set for one stage of the work may not hold for the next.
2. **Show the shape.** Before writing the roadmap, give the user one page:
   - the goal, in the user's words;
   - three to seven stages, each with its class and a one-line gate;
   - what is in and what is out, naming any throwaway builds, deferred features, and prototype
     evidence to reuse;
   - the user's constraints you found, each with its source;
   - the main risks;
   - at most five numbered questions, each with before and after and a recommendation, in
     `interview`'s round format.

   Stop until the user confirms or changes the shape. Write the roadmap only from the confirmed
   shape, and record where and when the user confirmed it.
3. **Choose and order.** Split the stages into phases, give each a class, and choose the
   playbooks and skills that fit it, in the order they run. Drop a package that the phase does
   not need, and add one the class list misses if the task calls for it. Write into the phase
   what the runner needs from each: the trigger, the method's essence, the pinned path, and how to
   check its result. Every step must be doable from the roadmap and the pinned packages alone.
4. **Name the likely misfire.** For each phase, say how it could succeed at the wrong thing, and
   which check catches it. A suite too lenient to fail: caught by the audit with deliberately
   wrong implementations. A speedup skipped work: caught by `check-benchmark` comparing the work
   done. A feature passes tests that only mock its boundary: caught by `check-runtime` on the real
   interface. A proposal answers the brief but not the need: caught by the user's criteria,
   written first.
5. **Name the gates.** For each phase, list the gates it relies on, what each must fail on (a
   null, broken, or tampered implementation, or a lie), and where its falsification lives
   (`policy-testing`). A gate that has not been seen failing at the current harness revision
   counts as unrun.
6. **Write the authority.** By default the runner may read, edit within the phase's scope, run
   checks, repair its own defects, and update records. List what else it may do, such as starting
   the next phase, committing to a named branch, or starting subagents (`policy-authority`).
   Then split the calls: what the runner decides under delegation (for example, design calls in
   named phases, recorded with reasons) and what the user decides (public API names, relaxing a
   gate, Plan edits, scope, budgets). Once the user approves the roadmap, the list is the user's
   explicit request for those actions. Everything not listed still needs the user.
7. **Set the budget.** Rounds, time, and usage, per phase and in total, the pace at which to spend
   it, and a reserve. Also set the stop count: how many same-class failures after convergence end
   a phase with a stated limit. Running out is a stop, not success.
8. **Name the agents** if the runner will start others (`policy-delegation`), as values for this
   roadmap:
   - who builds and who reviews, with the model and effort for each;
   - how many agents run at once, and how many processes at once, under what memory;
   - what always runs alone, such as real-browser runs and benchmarks;
   - the review interval, a trigger and never a stop, and any time cap, kept separate from it;
   - the bound on any single command;
   - how the runner notices a stalled agent.
9. **Name the runner.** An agent, which runs until a stop. Or the user, one phase at a time; then
   each phase gets a ready-to-paste instruction.
10. **Separate blocking stops from reviews.** A stop blocks only when the work can't go on
    without the user: a decision only the user can make, publishing, or a step only the user can
    do. Everything else is a review: the runner records it for the user's read, with its reason,
    evidence and how reversible it is, and keeps working. Write each phase's stops as
    "Blocking: ..." and "Reviews: ...". A class's default stops are reviews unless one of those
    reasons applies. For a judgment phase, list the decisions you can foresee, each with its
    recommended answer, proposed judge and reversibility, so the user sees up front which ones
    will need them.
11. **Mark decisions.** Every decision about the run is confirmed (the user said so, with where
    and when) or proposed. Product decisions go to the Plan, not here.
12. **Record the source.** Note the suite commit you built from (`git -C <suite> rev-parse HEAD`),
    so a later reader knows which version of the methods the roadmap carries.
13. **Check it cold.** Give a fresh agent only `roadmap.md`. It must say what it does first, how
    it judges a result, when it stops, what it may not do, and which of the user's constraints
    each phase honours. Fix whatever it got wrong. The cold read is a precondition for approval.
    Write every path in full from the repository root, give every budget a number, and define
    every term a fresh reader would not know, in a short glossary.
14. **Get approval.** Present the roadmap with its proposed decisions as numbered questions. Mark
    it approved only when the user says so, as version 1 with an empty Amendments section. A
    runner never starts an unapproved roadmap. An approved roadmap is not final: it changes by
    amendment (runner rule 4).

## 3. Runner rules

Every roadmap carries these rules unchanged. They bind whoever runs it, agent or user.

1. **Reread every iteration.** Start each iteration by reading `roadmap.md`, `progress.md`, and
   the records the phase names. Trust the files, not memory, so a fresh context loses nothing.
2. **Run only an approved roadmap.**
3. **Keep the run's state in `progress.md`.** It holds the phase, iteration, revision, verdicts,
   budget used, the failure ledger, the agents running, the calls for the user's read, the change
   proposals, next action, and what the run waits on. Its Resume block, at the top, says what a
   fresh context reads, in order, and the first action. Never write a separate handoff file: each
   fact lives in one place. Results go to the project's Plans, Tasks, and Specs.
4. **Change `roadmap.md` only by amendment.** The frame (the user's constraints, each phase's
   class, the Authority, the Budget total, and these rules) changes only with the user's yes. The
   work (phases, items, their gates and budgets) may change as the run learns. To change either,
   write a change proposal in `progress.md`: the kind (insert, modify, split, reorder,
   reclassify), why, the class, gates and likely misfire of anything new, its cost to the budget,
   and its judge:
   - agent: inserting a Task inside a phase, splitting a phase, or reordering without breaking a
     dependency. Apply it and record it as a review;
   - user, blocking: a new phase, a changed goal, the Budget total, a class with fewer checks, or
     the Authority.

   Apply an accepted change as a numbered entry in `roadmap.md`'s Amendments section (date, judge,
   change), raise the version, and cold-read only the changed phase. Work out again every phase
   that depends on a changed goal. Leave replaced text in place, marked with a pointer to its
   replacement. "Done" is judged against the current version. If the roadmap looks wrong (the
   wrong class, a check that cannot be built, the named misfire happening, a step that contradicts
   one of the user's constraints), that is a change proposal too.

   **Build every new item with the roadmap skill.** Any phase, Task or queue item added to a
   roadmap after approval, by either judge, is constructed with the `roadmap` skill pinned in
   "Built from" (`<suite>/roadmap/SKILL.md`), not written freehand. Choose its class (section 1);
   choose and pin the packages it draws from, and write its goal, verification, one iteration,
   done condition, likely misfire, gates, budget, and blocking stops and reviews (section 2,
   steps 3-5, 7 and 10), in the template's phase shape; then cold-read the new item alone (step
   13). An item too small for a phase, such as one Task inside a phase, still names its class,
   its acceptance, its gates and its misfire. Record in its change proposal that it was built
   this way. This rule is part of the runner rules, so every roadmap this skill writes carries it.
5. **Never weaken a check to pass it.** An expected result changes only for a specific reason,
   logged in the record that owns it. Relaxing a check, target, or budget needs the user.
6. **Count only gates that can fail.** A gate counts only if it has been seen failing on a wrong
   implementation at the current harness revision. A change to the harness or suite triggers its
   re-audit before its verdicts count.
7. **Converge instead of patching.** Update the failure ledger every iteration. When one part
   fails twice, when a fix moves a failure one step further on, or when reviews repeat a kind of
   finding, stop patching and converge (`policy-convergence`): gather every finding, list every
   dimension the part must cover, and redesign once. This holds for suites as well as code.
8. **Fix the last review's findings first,** then take the next planned step.
9. **Review on time.** Before waiting on an agent, set a wake for its next review. On every wake or
   reread, a review that is overdue runs now, on the latest checkpoint or a snapshot of the
   working tree, and is logged as missed. Each round or phase ends with an independent final
   review of its last commit, before the completion audit.
10. **Audit before done.** A phase is done only when an agent that did not do the work checks its
    done condition against the evidence, in a fresh context, tries to break it, and passes it.
    Self-checks do not count.
11. **Act within authority.** Read, edit within the phase's scope, run checks, repair your own
    defects, and update records. Do anything else, such as committing, pushing, deleting work you
    did not create, or widening scope, only if the Authority section lists it. Record each call you
    make under delegation in `progress.md`, for the user's read.
12. **Keep agents and processes clean.** Before each wait, check for your own stray processes and
    stop them by exact process id, after checking their parent chain. Never stop the user's own
    processes or anything by name.
13. **Stop** when:
    - a phase is done and the next is not authorized;
    - a blocking stop for the user is reached (a review is not a stop: record it and go on);
    - the budget or the reserve runs out (report it as not done, with the gap);
    - a converged part fails on the same class as many times as the phase's stop count (report a
      stated limit, with the evidence);
    - in a not readily verifiable or judgment phase, a round produces no new decision (end the
      phase early; a readily verifiable phase ends only at its done condition);
    - a decision is the user's, including a guarantee change;
    - a change proposal needs the user;
    - passing would mean weakening a check;
    - the user says stop.

    Record the state and the first resume action in `progress.md`.
14. **Claim only what you checked:** what ran, on which revision, and what is still unverified.
15. **Brief agents fully.** An agent you start gets a brief that stands alone: its goal, the steps
    and checks it needs, its write scope, its budget, the Agents values, and what to return.

## Return

Return the roadmap's path, the confirmed shape, the phases with their classes, the proposed
decisions waiting on the user, and the cold-read result. Then stop. You do not start the run.
