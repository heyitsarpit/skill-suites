---
name: orchestrate
description: >-
  Coordinate bounded workers across independent slices or a declared race. Own environments,
  dispatch, integration, and coverage evidence. Use for parallel work or a multi-task program;
  do not add coordination layers to work one agent can finish directly.
disable-model-invocation: true
metadata:
  kind: procedure
---

# Orchestrate

Fan out N workers over separate slices or a declared race. Read every result, integrate verified
outputs, and return one report. The coordinator owns assignment, shared resources, and integration.
Turn agreed intent and verification gates into worker briefs. Own integration, acceptance, and
repair.
Use available agent tools and configured models. If delegation is unavailable, work serially and
report the lost independence or coverage.

For an explicit pause or required handoff, use [the checkpoint procedure](references/pause.md).
For a standing program, use the [Orchestrate
playbook](../workflow-auto-mode/playbooks/orchestrate.md).
For independent full delivery, use
[Autopilot-full](../workflow-auto-mode/playbooks/autopilot-full.md).
For dependency chains, use [Autopilot-stack](../workflow-auto-mode/playbooks/autopilot-stack.md).
These playbooks own the workflow; this method owns bounded dispatch and integration.
A worker following a bounded assignment returns to its caller instead of selecting a new program.

## 1. Frame

1. State the done predicate, returned artifact or report, scope, run budget, and stopping condition.
   Read current Plans, Tasks, Specs, Git state, and linked supporting evidence. Use
   [to-task](../to-task/SKILL.md) when agreed work needs decomposition.
2. Choose slices, a race, or both. For a race, declare first verified pass or rank all before
   dispatch. First pass fits only when one worker can satisfy the whole outcome. Arena's calling
   workflow owns candidate synthesis.
3. Read the project agent graph produced by [setup-workflow](../setup-workflow/SKILL.md) when
   present.
   Evaluate node activation conditions against the request, scope, and valid evidence.
   Instantiate only needed roles; handle inline duties and preserve reused receipts.
   Use each selected node's model, reasoning, parent, scope, and returned evidence.
   Set workers N and concurrency from the request, graph, and available resources.
   Resolve unagreed limits before dispatch; include nested teams in the same program allowance.
   A helper call does not authorize another worker. Recheck explicit role reuse and independence.
4. Select ready slices with resolved prerequisites. Assign separate checkouts or disjoint write
   paths and name the integration base. Preserve dirty work. One owner controls shared runtimes and
   writes.
5. Give each worker the [standalone brief](references/worker-brief.md), including upstream findings.
   For a novel workflow, verify one representative slice before expanding dispatch.

## 2. Fan out

Dispatch ready workers concurrently within the chosen limit. Recompute readiness as prerequisites
finish. A failed prerequisite blocks its consumers. Add sub-coordinators only when needed to manage
the work. Continue independent work when another branch is blocked.

Use [execute-task](../execute-task/SKILL.md) for implementation and [review](../review/SKILL.md) for
independent implementation review. State specialist coverage limits. A small slice may use an
adequate executable check.

Keep bulk logs, captures, and large documents in accessible artifacts.
Assign bounded inspection when useful; require cited findings and evidence paths rather than raw
dumps.
Inspect consequential evidence directly before accepting a summary.

Track each worker's slice, write scope, base, current attempt, status, and returned evidence.
Keep resumable state in the owning Tasks; link bulky receipts under workflow/reference/.
Probe liveness through supported read-only status or logs. Elapsed time alone does not prove a
stall.
Compare observed activity with the phase's expected progress before replacing a worker.
Cancel or isolate a stalled attempt before granting its write scope to a replacement.

Require PASS, ISSUES, or BLOCKED with evidence. Workers report every defect they can prove, changed
paths, revision, checks and conditions, and unresolved work. Record dropouts as coverage gaps.

## 3. Aggregate and integrate

Inspect every worker's output and check results against its acceptance criteria and revision. For
measurements, check the revisions and sampling conditions named in the brief. Request one corrected
report when required evidence is missing; a second miss remains a gap. Every required slice needs a
result. Apply the declared race rule; a gap never counts as a pass.

Integrate verified outputs through the declared base and strategy. Serialize shared artifact and Git
writes; workers do not rebase shared branches. Recheck assembled behavior and invalidate evidence
changed by integration or contract revisions.

Drain completion events between integration steps; reconcile late results against the current base.
Accept a late artifact only after its scope, revision, and evidence remain valid.
After restart, recover Tasks, branches, receipts, and actual worker state before dispatching.
Never assume a saved agent identifier still names a live worker.

Before retrying failed work, name the cause and what the next attempt changes. Stay within the run
budget. Stop dispatch that would repeat a failed assumption.

## 4. Report

Account for every dispatched attempt as completed, failed, cancelled, or explicitly handed off.
At terminal boundaries, stop owned workers before returning; preserve only authorized handoffs.
Return a compact result table, evidenced issues, checks, integrated revision, gaps, and dropouts.
For a race, include the selection rule and why the chosen result satisfies it. Do not paste raw
dumps.

Apply [keep-intent-aligned](../keep-intent-aligned/SKILL.md) when findings change recorded intent or
leave material work unresolved. Route changes to their owners; keep material execution findings and
evidence in the owning Task. Use [workflow-cli](../workflow-cli/SKILL.md) for mechanics. On
continuation, check revisions and worker status before accepting delayed results. Clean up only
owned resources. Merge, deploy, publish, or start persistent monitoring only when authorized.
