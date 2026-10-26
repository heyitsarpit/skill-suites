---
name: playbook-build
description: >-
  Build ready Tasks: implement, self-check, run independent acceptance and review, repair, and
  record evidence. Handles one Task, a set in dependency order, parallel slices, refactors, visual
  parity, and long "keep working" runs. Stops at checked, uncommitted code unless delivery was
  requested. Use for "execute T3", "build the ready Tasks", or "keep going until done".
metadata:
  kind: playbook
  uses: [execute-task, check-task, review, check-runtime, diagnose, change-impact, to-task, to-spec]
  applies:
    - principle-claim-only-what-you-checked
    - principle-fix-root-causes
    - policy-code-composition
    - policy-code-correctness
    - policy-testing
    - policy-records
    - policy-authority
    - policy-delegation
---

# Build

- **Reads:** the ready Tasks, their Plan Verification targets, Specs, and the repository state.
- **Writes:** code within each Task's write scope, Task evidence, and the route.
- **Endpoint:** every authorized Task passes its required gates at the final snapshot, or a limit,
  blocker, or user decision is reached. Code stays uncommitted unless the user asked for commits;
  publishing and landing belong to `playbook-ship`.
- **Skills:** this playbook is only the outline. Before each step, open the `SKILL.md` of the
  skill it names, in the folder next to this playbook (`<skills-root>/NAME/SKILL.md`), and
  follow that method. Also open the principles and policies listed under its
  `metadata.applies`. Do not run a step from this outline alone.

Require a ready owning Task before any code change. With none, return to `playbook-plan` or draft
one with `to-task` for a small, clear change.

## Steps

1. **Confirm readiness.** Check each Task against its Specs, Plan Verification targets, blockers,
   and the actual Git state. Valid records and a plausible design are not product evidence.
   Resolve missing contracts through `to-spec` or report them; refine affected Tasks after changes.
2. **Prove a narrow path first.** Reuse current complete-path evidence; otherwise get one checked,
   narrow consumer path working before broad implementation.
3. **Implement.** Run `execute-task` for each Task: implementation, tests, lint, and self-checks.
   Keep coupled work with one author. Fan out independent ready Tasks in parallel only when write
   scopes separate cleanly, using the fan-out procedure in `policy-delegation`.
4. **Check acceptance independently.** Check each code-ready patch, in proportion to its
   consequences: run `check-task` in a fresh context, never by the author, with the actual patch
   and evidence. Use `check-runtime` for missing complete-path evidence on
   the real interface. Run `review` when the Task or the user requires independent review.
5. **Repair.** Return product failures to the author; contract or design gaps to the Spec owner;
   unclear causes to `diagnose`. Repeat affected checks after each repair. A changed patch, base,
   or dependency invalidates affected verdicts. Release dependent Tasks only on current passing
   gates.
6. **Assemble and verify.** When several Tasks combine, check the assembled snapshot against every
   required target of the authorized scope. Deferred, failed, blocked, or unexercised required
   targets prevent a completion verdict.
7. **Record.** Store verdicts and evidence in the Tasks. Mark a Task done only after its required
   gates pass at the final snapshot. Update the route.

If you delegate a step, follow `policy-delegation`: hand over installed skill paths, not names.
Product questions go to the user; workers repair technical findings.

## Kinds of build work

| Situation | Also read |
|---|---|
| Change structure, keep behavior | [refactoring](references/refactoring.md) |
| Match an agreed appearance | [visual parity](references/visual-parity.md) |
| "Keep working until done", many Tasks, or a long program | [long runs](references/long-runs.md) |

## Return

Consumer outcome, chosen shape and reason, Task paths, snapshot, verdicts per gate, evidence
locations, open gates, and the next authorized boundary. Recommend `playbook-ship` when the user
wants the work published.
