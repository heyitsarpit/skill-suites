# Fan out parallel work

Use this when several independent slices, or a declared race between candidates, run at once.
You are the coordinator: you own dispatch, dependencies, limits, worker lifecycle, and gate
progression. Do not add coordination for work one agent can finish directly.

## 1. Frame

1. State the done predicate, the returned artifact or report, scope, run budget, and stopping
   condition. Read current Plans, Tasks, Specs, Git state, and linked evidence.
   Report missing decomposition or acceptance before dispatching dependent work.
2. Choose slices, a race, or both. For a race, declare before dispatch whether the first verified
   pass wins or all candidates are ranked. First pass fits only when one worker can satisfy the
   whole outcome.
3. Choose models from `setup-workflow`'s records; preserve explicit overrides. Start only the
   workers the work needs. Include nested teams in the same budget. Recheck required independence.
4. Select ready slices with resolved prerequisites. Assign separate checkouts or disjoint write
   paths and name the integration base. Preserve uncommitted work. One owner controls shared
   runtimes and writes. Include checker build outputs in write scopes.
5. Give each worker a standalone brief with method paths and upstream findings.
   For a novel workflow, run one representative slice and get its checker's passing verdict before
   expanding. Fix pilot findings and recheck before scaling.

## 2. Dispatch

Dispatch ready workers concurrently within the chosen limit. Recompute readiness as prerequisites
finish. A failed prerequisite blocks its consumers. Continue independent work when another branch
is blocked. Add sub-coordinators only when the work needs them.

Use `execute-task` for implementation and `review` for independent implementation review.
State specialist coverage limits. A small slice may use an adequate executable check.

Keep bulk logs, captures, and large documents in files. Require cited findings and evidence paths,
not raw dumps. Assign substantive evidence inspection to the checker; its verdict must cover the
real artifact.

Track each worker's slice, write scope, base, attempt, status, and returned evidence. Keep
resumable state in the owning Tasks; link bulky receipts under `workflow/reference/`.
Probe liveness through read-only status or logs.

Workers report every defect they can prove, changed paths, revision, checks and conditions, and
unresolved work. Record dropouts as coverage gaps.

## 3. Check and integrate

Send every required output to its checker with acceptance, snapshot, and evidence conditions.
Check that the receipt exists and matches the assignment. The checker verifies substantive claims,
including measurement conditions, and returns a current verdict. Apply the declared race rule to
checked results.

Give the integrator the verified inputs, exact base, strategy, and shared write scope. It owns
assembly and conflicts; workers do not rebase shared branches. Check assembled behavior and
affected contracts. Release consumers only on current verdicts.

Handle completion events between integration steps; reconcile late results against the current
base. Send a late artifact to its checker before releasing it, keeping its scope and revision.

## 4. Report

Account for every dispatched attempt as completed, failed, cancelled, or explicitly handed off.
Stop owned workers before returning; keep only authorized handoffs.
Return a compact result table, evidenced issues, checks, integrated revision, gaps, and dropouts.
For a race, include the selection rule and why the chosen result satisfies it.

Apply `policy-records` when findings change recorded intent or leave material work unresolved.
Record material execution findings and evidence in the owning Task. After record edits, run
`workflow format PATH --write` for each changed record, then `workflow check`, and review the diff.
On continuation, check revisions and worker status before accepting delayed results.
Clean up only owned resources. Merging, deploying, publishing, or persistent monitoring follow
`policy-authority`.
