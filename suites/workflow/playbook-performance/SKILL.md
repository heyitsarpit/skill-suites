---
name: playbook-performance
description: >-
  Make something faster or lighter against a named workload and budget: one measured improvement,
  or a hillclimb of repeated measured attempts toward a target. Use for "make X faster", a
  performance pass on the route, or sustained tuning toward a number.
metadata:
  kind: playbook
  uses: [to-task, performance, hillclimb, check-benchmark, execute-task, to-spec, reimagine-speed]
  applies:
    - principle-design-for-performance
    - principle-explain-measurements
    - principle-claim-only-what-you-checked
    - policy-testing
    - policy-records
    - policy-authority
    - policy-delegation
---

# Performance

- **Reads:** the Plan's budgets, Specs, the owning Task, and current measurements.
- **Writes:** measurements, at most the authorized changes, and Task evidence.
- **Endpoint:** the target is proved, the bounded pass ends, or the budget runs out. Code stays
  uncommitted unless the user asked; publishing belongs to `playbook-ship`.
- **Skills:** this playbook is only the outline. Before each step, open the `SKILL.md` of the
  skill it names, in the folder next to this playbook (`<skills-root>/NAME/SKILL.md`), and
  follow that method. Also open the principles and policies listed under its
  `metadata.applies`. Do not run a step from this outline alone.

## Pick the mode

- **One improvement:** one named slowness or resource problem. Measure, change one thing, prove it.
- **Hillclimb:** repeated rounds toward a measurable target, such as latency, throughput, a score,
  or a pass rate.
- Without a target, propose one from the baseline. For an ambitious target, recommend
  `playbook-reimagine` or `reimagine-speed` first.

## Steps

1. **Open the Task.** Before measuring, create or reuse the owning Task with `to-task`. Record the
   workload, metric, behavior to preserve, budget, stopping condition, and acceptance. Keep an
   unknown target proposed, not agreed.
2. **Baseline.** Capture a representative baseline and vet it with `check-benchmark`. Record the
   actual work done and errors, not only time. Reuse a current baseline only under matching
   conditions. For a hillclimb, report the checked baseline and proposed target to the user before
   optimizing.
3. **Find and choose.** Run `performance` in measured mode to find the limiting cost and choose
   one justified attempt. State the work removed, costs added, and effects on correctness,
   freshness, and memory. Consequential contract changes go through `to-spec` before dependent
   work.
4. **Change.** Make the bounded change with `execute-task`. Do not stack unmeasured changes;
   preserve unrelated edits.
5. **Measure independently.** A checker independent of the author compares the complete path at
   baseline and final revisions under comparable conditions, through `check-benchmark`. Check all
   promised results, ordering, persistence, and regressions. Keep only justified gains. Return
   product or missing-test failures to the author, harness defects to their author, and contract
   gaps to step 3. Recheck repaired snapshots.
6. **Hillclimb only: repeat.** Run `hillclimb` for the attempt loop and ledger: one isolated
   attempt at a time, each measured against the accepted baseline. Rejected or inconclusive
   attempts never advance the baseline. Guarantee changes return to the Spec before dependent
   tuning.
7. **Close.** Stop at the target, the budget, a hold, or a demonstrated dead end. Never quietly
   change the metric. Report an unmet target honestly. Keep the ledger before cleaning scratch
   files. Update the route.

If you delegate a step, follow `policy-delegation`: hand over installed skill paths, not names.

## Return

Workload, baseline to final with units, work completed, correctness results, tradeoffs, attempt
verdict counts for a hillclimb, revisions, the Task ledger, evidence, and the remaining gap.
