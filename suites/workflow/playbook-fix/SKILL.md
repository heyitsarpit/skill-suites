---
name: playbook-fix
description: >-
  Diagnose and repair a defect: reproduce it or analyze a supplied capture, prove the cause, then,
  when repair is requested, fix it and show the original symptom failing before and passing after.
  Use for "this is broken", a failing test, a live symptom, or a trace, profile, heap, or dump.
  Diagnosis alone stops at findings.
metadata:
  kind: playbook
  uses: [diagnose, change-impact, to-task, to-spec, execute-task, check-runtime, check-task, review]
  applies:
    - principle-fix-root-causes
    - principle-design-for-verification
    - principle-claim-only-what-you-checked
    - policy-testing
    - policy-records
    - policy-authority
    - policy-delegation
---

# Fix

- **Reads:** the symptom or capture, the matching Task and contracts, and the repository state.
- **Writes:** diagnosis evidence, a repair within a Task's scope, and Task evidence.
- **Endpoint:** with diagnosis only, a cited cause or the next discriminating observation. With
  repair requested, a checked patch whose original reproduction fails before and passes after.
  Code stays uncommitted unless the user asked; publishing belongs to `playbook-ship`.
- **Skills:** this playbook is only the outline. Before each step, open the `SKILL.md` of the
  skill it names, in the folder next to this playbook (`<skills-root>/NAME/SKILL.md`), and
  follow that method. Also open the principles and policies listed under its
  `metadata.applies`. Do not run a step from this outline alone.

## Pick the mode

| What you have | Mode |
|---|---|
| A failure you can trigger, a failing test, or a bug report | Live diagnosis |
| A running system with an unknown cause (slow, stuck, leaking) | Live diagnosis, capture first |
| Only a supplied trace, profile, heap, or dump | Capture analysis; no live reproduction |

## Steps

1. **Frame.** Recover the consumer's failing action and the expected final state. Find the
   matching Task and relevant contracts. Reuse a valid supplied reproduction instead of starting
   over. Use `change-impact` for unclear boundaries.
2. **Diagnose.** Run `diagnose`.
   - *Live:* name the revision, running instance, and workload, then reproduce on the real surface,
     in owned or authorized test state. For a running
     system, capture a profile, heap, trace, or blocked state suited to the symptom, and label
     instrumentation overhead and incomplete access. Test the strongest mechanism with a
     discriminating probe in a disposable environment. If a probe is inconclusive, repeat the
     cheapest distinguishing probe within budget and keep the failed evidence.
   - *Capture:* treat the supplied artifact as fixed data. Identify its format, capture conditions,
     revision, time range, and symbols; missing provenance limits attribution, so record it instead
     of guessing a source line. Convert large data into a queryable shape with existing tools and
     keep the originals. Compare paired captures only under comparable conditions. Do not run live
     probes; name the one that would settle the question. Recheck revised findings within budget,
     and keep unresolved provenance as a limitation.
   - Separate a hot frame, retaining path, or timing correlation from a demonstrated cause.
     A plausible story is not a cause. If a fix already exists, compare it with the failing
     baseline before writing another.
3. **Stop here for diagnosis only.** Return the findings. Repair needs the user's request.
4. **Prepare the repair.** Plan the smallest repair the evidence justifies. Draft or reuse the
   owning Task with `to-task`. An enforcement defect needs no new guarantee; a consequential
   contract gap goes through `to-spec` first. Refine the Task against settled contracts and require
   readiness.
5. **Repair.** Run `execute-task` with the cause, original reproduction, settled contract, write
   paths, and pass predicate.
6. **Prove it.** Run the original reproduction at the final revision with `check-runtime`: it must
   fail before and pass after, for the stated reason. Exercise affected public behavior and needed
   recovery; do not substitute an easier path. Run `check-task` independently, and `review` when
   required. Return defects to step 5, contract gaps to step 4, and missing reproduction evidence
   to step 2. Recheck repaired snapshots and keep the original symptom and acceptance.
7. **Record.** Keep findings and evidence in the Task throughout; mark it done only after required
   gates pass. Clean up owned instrumentation and processes after preserving evidence.

If you delegate a step, follow `policy-delegation`: hand over installed skill paths, not names.

## Return

The failure, demonstrated cause or strongest hypothesis with its confidence, decisive observation,
source attribution, capture paths, repair, before and after evidence, revision, and remaining
limits. For a performance cause, recommend `playbook-performance`.
