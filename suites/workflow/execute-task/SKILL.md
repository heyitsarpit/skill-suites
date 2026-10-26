---
name: execute-task
description: >-
  Implement one ready workflow Task, or an authorized set, as mergeable code with self-check
  evidence: features, behavior-preserving refactors, integration changes, and repairs. Continues
  checks and repairs within the authorized scope. Independent acceptance uses check-task.
metadata:
  kind: procedure
  applies:
    - policy-code-composition
    - policy-code-correctness
    - policy-testing
    - policy-records
    - policy-authority
    - principle-fix-root-causes
    - principle-claim-only-what-you-checked
---

# Execute Task

Deliver the authorized Task or Task set through implementation, self-checks, repairs, and record
updates. Independent acceptance checking is a separate step through `check-task`.

## 1. Establish readiness

Match the request to a Task and its Plan and Spec commitments. Read its acceptance, the relevant
Plan Verification targets, and the Spec Requirements and Invariants before editing.

Check Task blockers and the actual Git base and uncommitted state against the assignment.
Resolve required prerequisites and account for existing work; a matching Task alone is not ready
work. Return unresolved blockers or conflicting live state. Preserve unrelated work.
If no Task matches, report the missing scope; never substitute unrelated ready work.
Use `change-impact` when boundaries or pivotal facts are unclear.

For small impact with unchanged contracts and settled assumptions, reuse the existing design and
proceed. Otherwise surface behavioral gaps before affected code; never silently change an agreed
guarantee. Use `to-design` for implementation-shape decisions when needed. Resolve objective
conflicts with the user and continue unaffected authorized work.

## 2. Implement

Implement against the Task, current contracts, cause and reproduction findings, write paths, exact
base, and checks. Integrate consumers within scope. One writer owns each shared artifact or Git
operation.

1. Work in bounded slices. Exercise a narrow complete path early, and check acceptance before
   expanding.
2. **Refactors that preserve behavior:** capture or reuse a behavior baseline first. Check each
   move. Type checks alone do not prove preserved behavior.
3. **Internal API replacements:** inventory callers, migrate them, and remove the old path within
   the migration boundary. Preserve external compatibility. Give temporary adapters a removal
   condition and include the cleanup in acceptance. Declare permitted intermediate failures and
   require final static and runtime checks at the boundary.
4. **Repairs:** fix the demonstrated cause at its owner. Use `diagnose` only for an unresolved
   cause; reuse settled reproduction. After two failed repairs under one premise, question the
   premise before another patch.
5. **Tests:** write missing assigned repeatable public-boundary tests. Missing tests are
   implementation work. Run the assigned checks on the final snapshot. A build alone does not
   prove behavior.

## 3. Lint and format

Read the configured commands from `setup-workflow`'s tools record.

1. Run the formatter. If it only checks, apply the required formatting, then inspect the diff.
2. Run lint. Fix every error and warning within the write scope.
3. Rerun formatting and lint after repairs.

Pass requires successful formatting and zero lint errors and warnings. Inspect the output, not
only the exit status. Do not suppress diagnostics or weaken rules. Return out-of-scope failures.
If no commands are recorded, report lint and formatting as blocked.

## 4. Repair and record

When acceptance checking returns findings, repair product defects and missing assigned tests.
Surface contract gaps and objective conflicts instead of absorbing them. Preserve acceptance while
repairing. When a defect escaped existing checks, strengthen the affected checks before reusing
their evidence. Repeat affected checks after each repair. A changed patch, base, or dependency
invalidates affected verdicts; get results for the final snapshot.

Store findings, snapshot, commands, conditions, verdict, and status in the Task's supported
fields. Refresh affected Plan procedures through `to-plan` within write scope; otherwise report the
needed edit and its location. For each changed record, run `workflow format PATH --write` with the
actual path, then `workflow check`, and review the diff.

Mark the Task done only when all its required gates pass, including any independent acceptance,
review, or integration it names. Otherwise keep completion pending.

## 5. Return

Return the patch and snapshot, commands run and their results, conditions, checked acceptance,
record locations, defects, and remaining blockers or unrun scope. Continue required review, repair,
integration, and verification within the authorized scope without routine confirmation. Stop at
completion, a limit, a hold, or a genuine user decision.
