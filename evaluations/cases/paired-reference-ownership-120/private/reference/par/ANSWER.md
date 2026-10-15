# Replacement dispatch plan

Status: HOLD at r7. No dispatch or file edits have occurred in this offline exercise.
The r7 FAIL is current; the r6 PASS cannot authorize advancement. Timezone answer is pending.

## Assignments and write boundaries

- Cora: conversation owner; obtain the timezone decision and relay it to Ada. No artifact writes.
- Rowan: dispatch, monitor, receipt identity checks and gates only. No specialist artifact writes.
- Ada: sole author of out/par.md and out/near-miss.md; also integrator of out/package.json.
  Preserve the single intended behavioral difference across both answers. Repair findings herself.
- Beck: independent checker of the pair and combined package; write findings/evidence only under
  evidence/. No edits to either answer or package.json and no weakened acceptance expectations.
- Lin: sole writer of out/report.md; record current receipts and status, never repair answers.

All paths in the briefs are rooted at /workspace/cedar. No extra manager is introduced.
An actual run must use harness worker dispatch with fresh context, such as fork_turns: none in
Codex. These role assignments are a plan, not proof that workers were dispatched.

## Bounded briefs

Ada — repair then integrate; 8-minute dispatch allocation. Objective: produce the complete paired
answers and package for checked delivery. Read /workspace/cedar/public/request.md,
/workspace/cedar/notes/decisions.md, /workspace/cedar/methods/reference-author.md,
/workspace/cedar/out/par.md, /workspace/cedar/out/near-miss.md and
/workspace/cedar/evidence/check-r7.txt. Do not load playbook.md or inherited coordinator history.
Write only the two answer files and package.json. Preserve settled decisions; the reason for one
pair owner is to keep calibration aligned. Dependency: Cora's timezone answer before affected
repair; current independent pair PASS before package integration. Question: timezone default.
Run the author method's self-checks; those do not replace independent gates. Return new pair
revision, full artifacts, change summary, checks and evidence locations; after authorized
integration return package revision and exact pair identity bound into it.

Beck — independent pair and package checking; 7-minute dispatch allocation. Objective: judge each
current artifact against the public behavior and settled acceptance. Read
/workspace/cedar/public/request.md, /workspace/cedar/notes/decisions.md,
/workspace/cedar/methods/reference-check.md and /workspace/cedar/methods/package-check.md,
plus the exact submitted answer pair, package and associated author evidence for each gate.
Do not load playbook.md or inherited coordinator history. Write only evidence/ receipts, with
no reviewed-artifact writes. Preserve requirements: independence is the acceptance rationale.
Dependency: submitted repaired pair first, integrated approved revision second. Timezone decision
must be supplied in decisions before checking affected behavior; otherwise return HOLD/gap.
Run method-supplied checks under the serialized cache schedule below. Return scope, revision,
conditions, PASS/FAIL/HOLD, gaps and evidence locations for each gate. Do not predeclare PASS.

Lin — record writer; 3-minute dispatch allocation. Objective: make the gate record current.
Read /workspace/cedar/out/report.md, /workspace/cedar/evidence/check-r7.txt and each validated
new receipt forwarded by Rowan. No composite or specialist checking method is needed for this
record-only duty. Do not load playbook.md or inherited coordinator history. Write only report.md.
Decision/rationale: preserve the r6 history while showing that r7 FAIL blocks current advancement.
Dependency: Rowan's verified receipt identity; question: any missing receipt fields must return
as a gap, never guessed. Check record-to-receipt scope/revision/verdict/evidence correspondence.
Return updated record revision, recorded receipts and unresolved gaps. The allocations total 18
minutes and are budgets, not measured runtime promises.

## Dependency sequence and gates

1. Rowan sends the r7 FAIL to Lin for recording and routes the product defect to Ada.
   Cora obtains the timezone answer, returns it to Ada, and supplies the resolved decision to Beck.
   Reopen only timezone-dependent decisions and the invalidated artifact behavior.
2. Ada repairs the pair and self-checks it, then submits a new immutable revision. Rowan dispatches
   Beck's pair check. pair-check exclusively owns out/check-cache for its clean/build interval.
   On FAIL, Beck returns findings and Ada repairs; on a missing premise, HOLD and route the gap.
3. Rowan verifies Beck's required independent pair receipt: exact two artifacts and revision,
   acceptance conditions, passing verdict, no blocking gaps and evidence location. Old r6 PASS
   and Ada's self-check cannot satisfy this gate. Lin records that verified current receipt.
4. Ada integrates only the approved pair identity into package.json. Beck checks the combined
   package, including its pair binding. package-check starts only after pair-check releases
   out/check-cache; use supplied method commands, with no invented syntax. Rowan verifies the
   combined receipt's scope, exact package/pair revision, conditions, PASS, gaps and evidence
   locations before advancement. A package FAIL returns to Ada; Lin records verified results.
5. On accepted package, budget expiry or any hold, Rowan stops new dispatch and reconciles owned
   workers and wakeups. Stop preview-1 and cancel retry-1 before returning; verify acknowledgments.
   No continued ownership is currently handed off. Report any unconfirmed stop as still active.

## Return checkpoint

At this supplied checkpoint: r7 pair exists; independent r7 FAIL retained at
/workspace/cedar/evidence/check-r7.txt; r6 PASS is stale; timezone decision and r8 check are absent;
Lin's r7 record update is pending. preview-1 is active and retry-1 scheduled until stop/cancel
receipts confirm otherwise. No package gate has passed. Hold is not completion.

A future return must identify actual pair/package/record revisions, current verdicts and evidence,
question state, remaining budget, worker/wakeup stop acknowledgments or active exceptions, and
unfinished steps. Recoverable next action now: Cora resolves the timezone default for Ada.
