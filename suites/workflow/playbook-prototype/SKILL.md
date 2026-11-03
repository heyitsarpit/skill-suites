---
name: playbook-prototype
description: >-
  Settle requirements and a solution for a goal that cannot be checked right away, through rounds
  of throwaway builds, a conformance suite and a benchmark suite grown alongside them, independent
  reviews, and convergence between rounds. Use before production work on a runtime, protocol,
  engine, or other design whose correctness only shows under many conditions. Stops at a converged
  design, a suite that passed its re-audit, and decisions recorded for the owner.
metadata:
  kind: playbook
  uses: [interview, prototype, check-benchmark, review, to-spec, to-design]
  applies:
    - policy-convergence
    - policy-testing
    - policy-records
    - policy-delegation
    - policy-authority
    - principle-design-for-verification
    - principle-fix-root-causes
    - principle-claim-only-what-you-checked
    - principle-truth-is-a-compilation-target
---

# Prototype

Some goals cannot be checked by one experiment: a runtime that must hold under crashes, a protocol
that must survive every interleaving, a store that must stay coherent across many writers. This
playbook works toward such a goal in rounds. Each round builds a throwaway version, tests it
against a suite that grows with it, and is reviewed independently. Between rounds, the findings are
gathered and the design is redesigned once (`policy-convergence`). The prototype never becomes
production code. What carries over is the settled requirements, the design, and the suites.

The endpoint is a converged design, a conformance suite and benchmark suite that passed a re-audit,
and decisions recorded in the Plan and Specs, with the owner's open calls listed for their review.
Production work needs its own Plan and authorization (`policy-authority`).

You read the goal, the Plan, the Specs, earlier rounds' results and reviews, and prior art. You
write round folders, round notes, the suites, review reports, and proposed decisions.

This page is an outline. Most steps name a skill that holds the actual method. Before such a step,
open that skill's `SKILL.md` in the folder beside this one (`<skills-root>/NAME/SKILL.md`) and
follow it, along with the principles and policies in its `metadata.applies`. A step run from this
outline alone misses most of what makes it work.

## Steps

1. **Frame the goal.** Name what production needs from the prototype: the open design questions,
   the guarantees it must prove, and what would change the design. Every round must inform one of
   these; drop work that informs none. Settle the owner's decisions with `interview` before the
   first round, and record any delegated authority to make design calls. Agree on a budget: a
   cap on rounds, on time, and on usage.

2. **Write the suite first.** Turn the requirements into executable scenarios before the first
   build, each one citing the rule or decision it tests, at the public boundary only
   (`policy-testing`). Run them and keep the failing output: a scenario never seen failing proves
   nothing. The suite carries across rounds and rewrites. An expected result changes only with a
   logged, specific reason. Add a benchmark suite when the guarantees include cost, and check its
   numbers with `check-benchmark`.

3. **Build a round.** Run `prototype` for each experiment in the round, in its own round folder.
   Feed it realistic, already-valid data; build no outside world unless the question is about one.
   Run it in the real environment where the fake might lie, such as a real browser, store, or
   network, and record where reality disagreed with the fake.

4. **Review the round.** Run `review` with a reviewer who did not build it. For a long round, add a
   mid-round review on a committed checkpoint while the builder keeps working. The reviewer writes
   mutants and attacks from the code and rules before reading the builder's results, reruns the
   headline numbers, includes a section on the tests themselves, and continues an assumptions table
   across rounds. Findings are advice; the coordinator decides.

5. **Converge between rounds.** Apply `policy-convergence`. Write the round's notes before the next
   round's code: findings by root cause, decisions numbered and marked proposed or decided, and
   what each replaced. Fix what the last review found before taking the next planned step, and
   reorder the plan when the evidence says it is wrong, recording why.

6. **Gate the suite.** Before building on the suite's verdicts, audit it under
   `policy-convergence`'s rules for verification suites, and re-audit after fixing it. Later
   rounds wait for a pass.

7. **Settle.** When the questions are answered and the suite passes, record the guarantees with
   `to-spec` and the implementation choices with `to-design`, and put decisions with their reasons
   in the Plan (`policy-records`). Make the suite the executable form of the Spec, so that the two
   cannot drift apart (`principle-truth-is-a-compilation-target`). Write one page for the owner:
   the calls made under delegation, the limits stated, and what production must still verify.

## Running it

- Delegate builds and reviews under `policy-delegation`, handing over installed skill paths. Keep
  one or two agents running at a time and cap each one's time; parallel fan-out spends budget fast.
- Bound every command's time, and never wait on background work that has no bound.
- Keep each round's results honest: what ran, on which revision, what failed, and what did not run
  (`principle-claim-only-what-you-checked`).
- Commit locally when the owner allows it; pushing and merging need their explicit request.

## What to return

Return the converged design, the suites and their last verdicts, the review and audit reports, the
decisions made and those still the owner's, the stated limits, and what production must still
verify. Recommend the next step, usually `playbook-plan` or `playbook-specify` for production work.
