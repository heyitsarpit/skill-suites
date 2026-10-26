---
name: execute-task
description: >-
  Deliver one bounded workflow Task as mergeable code with acceptance evidence.
  Use for features, behavior-preserving refactors, integration changes, and repairs.
  Continue checks and repairs within the authorized Task or Task set.
metadata:
  kind: procedure
---

# Execute Task

Deliver the authorized Task or Task set through implementation, checks, repairs, integration, and
records. Use implementation guidance (`execute-task`) and acceptance
checks (`check-task`) where needed.

## 1. Establish readiness

Match the request to a Task and its relevant Plan/Spec commitments.
Read relevant Plan Verification targets and Spec Invariants before implementation.
Inspect Task blockers and current Git/base/dirty state. Resolve required prerequisites and account
for existing work before implementation; a matching Task alone is not ready work.
If none matches, report the missing scope; never substitute unrelated ready work. Use `change-impact` for unresolved boundaries.

For small impact with unchanged contracts and settled assumptions, reuse design and proceed.
Otherwise surface behavioral gaps before affected code. Do not silently change agreed guarantees.
Use `to-design` for implementation-shape decisions when needed.
A bounded unchanged-contract slice can assign design assessment and implementation to one author.
Resolve objective conflicts with the user; continue unaffected authorized work.

## 2. Implement to a mergeable state

Implement against the matching Task, current contracts, cause/repro findings, write paths, exact
base, and checks. Apply implementation guidance (`execute-task`) and the
installed lint reference (`setup-workflow`). Integrate consumers
within scope.
One writer owns each shared artifact or Git topology operation.
Build and run assigned checks; exercise a narrow complete path early.
After two failed repairs under one premise, use
`principle-fix-root-causes` before another patch.

## 3. Check and record

Assign Task acceptance checking (`check-task`), reusing current scoped
evidence.
Keep required checking independent of the implementer.
Repair product defects and missing assigned tests; surface contract gaps and objective conflicts.
Preserve acceptance when repairing findings.
When a defect escapes existing checks, strengthen affected checks before reusing their evidence.
Keep repairs within authorized scope and preserve agreed guarantees.
Repeat affected checks after repairs. Changed patches, bases, or dependencies invalidate affected
verdicts; obtain results for the final snapshot.
Refresh affected Plan procedures through `to-plan` within write
scope;
otherwise report the needed edit and location.

Store findings, snapshot, commands, conditions, verdict, and status in the Task's supported fields.
For each changed workflow artifact, run `workflow format PATH --write`.
Replace `PATH` with that artifact's actual path. Run `workflow check` and review the diff.
Mark done only when all required Task gates pass. If the Task's acceptance still needs integration
or review, keep completion pending until those gates pass. Use `policy-records` for
material commitment/evidence
changes.
Return patch, snapshot, checked acceptance, record locations, and remaining work.
Continue required review, repair, integration, and verification within the authorized execution
scope without routine confirmation. Stop at completion, a limit, a hold, or a genuine user decision.
Return unresolved gates honestly. Publication, merging, and deployment need their own authority.

## Merged from `implement-task`

Verbatim content of the archived `implement-task` package. A later rewrite integrates it.

## Implement the assigned slice

Before editing, check Task blockers and actual Git/base/dirty state against the assignment.
Return unresolved blockers or conflicting live state; preserve unrelated work.

1. Implement bounded slices; check acceptance before expanding.
2. For behavior-preserving refactors, capture or reuse a behavior baseline. Check each move; type
   checks alone do not prove preserved behavior.
3. For internal API replacements, inventory callers, migrate them, and remove the old path within
   the migration boundary. Preserve external compatibility. Give temporary adapters a removal
   condition; include cleanup in acceptance. Declare permitted intermediate failures and require
   final static/runtime checks at the boundary.
4. For repairs, apply `principle-fix-root-causes`. Use `diagnose` only for unresolved causes; reuse settled reproduction.
5. Write missing assigned repeatable public-boundary tests using `policy-testing`. Run the assigned checks on the final snapshot. Return actual results and
   explicit blocked or unrun scope; a build alone does not prove behavior.

Run the lint and formatting procedure below; repair diagnostics within scope.

Return the patch/snapshot, actual commands and results, conditions, defects, and remaining blockers.

### Lint and formatting

Use `setup-workflow` for configured lint and formatter commands.


1. Run the formatter. Apply required formatting if it only checks; inspect the diff.
2. Run lint. Fix every error and warning within the assigned write scope.
3. Rerun formatting and lint after repairs. Return commands, output, and snapshot identity.

Pass requires successful formatting and zero lint errors and warnings. Inspect output, not only
exit status. Do not suppress diagnostics or weaken rules. Return out-of-scope failures to the
caller.
Checkers assess final receipts; rerun only read-only commands. Return mutating checks to the
implementer.
