---
name: policy-delegation
description: >-
  Separate pipeline coordination from artifact work and disclose context by assignment.
  Apply when composing workflows, delegating methods, or writing multi-role instructions.
metadata:
  kind: policy
---

# Coordination policy

## Assign work

- Coordinator: dispatch, monitor, route failures, advance gates.
- Author/executor: produce artifacts. Integrator: combine outputs. Record writer: update records.
- Checker: judge artifacts and evidence; return findings. Authors repair artifacts.
  Checkers do not edit reviewed artifacts or weaken expectations.
  Keep required checking independent of authors.
- Assign each needed duty; reuse compatible roles explicitly. Coordinators may also do specialist
  work when directly using a method.
- In Workflow, the coordinator may run the playbook and coordinate composite procedures with
  bounded workers, without another manager per method.
- Use harness tools to dispatch actual workers. Role labels alone do not assign work.
- Checks that clean or rebuild the same output share write scope. Serialize them or isolate outputs.

## Disclose only what the role needs

- Resolve commands, project inputs, and installed methods from the assigned absolute checkout.
  Check that checkout before declaring an input missing or choosing a fallback.
- Coordinator reads the scenario playbook and invokes relevant composite procedures. Specialists
  invoke assigned skills by registered name; each skill selects its own references. Never hand
  specialists a coordination entrypoint or another skill's internal files. If a worker cannot
  discover or load an assigned skill, report the capability gap.
- Follow named skills and their applicable dependent methods within the assigned phase.
  Conditional invocation is required when its trigger applies. Reuse already loaded instructions.
  Each method owns dependency selection; playbooks need not enumerate its dependent skills.
  Load dependencies as their triggers arise, not the whole graph in advance.
  For review, apply relevant criteria without executing authoring, implementation, or experiment
  phases outside the assignment.
- Start specialists with fresh context; in Codex, set `fork_turns: none`.
  Supply a complete bounded brief instead of inheriting the coordinator's conversation.
- Brief each role with its objective, phase, inputs, decisions, rationale, scope, checks, budget,
  and return shape. Include relevant principles, dependencies, and unresolved questions.
- Use `setup-workflow` for project tools and model preferences. The
  selected playbook supplies
  assignments and limits. Planning/design supplies commitments and checks. Leaves retain local
  guards.

## Advance on checked evidence

- Checker inspects artifacts and evidence; returns scope, revision, conditions, verdict, gaps,
  and evidence locations.
  Challenge omitted applicable methods as well as application of the chosen methods.
- Coordinator checks receipt identity and currency; advances only on required passing verdicts.
- Check combined artifacts after integration. Self-checks do not satisfy required independent gates.
- Relay product questions through the conversation owner. Return answers to the assigned writer.

## Stop and hand back

At the endpoint, budget, or hold, stop new dispatch and reconcile owned workers and wakeups.
Stop them before returning unless their continued ownership is explicitly handed off.
Report unstopped resources honestly. Return actual state, retained evidence, and a recoverable
checkpoint for unfinished work; a pause is not completion.

## Route failures

| Failure | Return to |
|---|---|
| Tool, model, delegation | Setup/coordinator |
| Product defect | Executor |
| Contract gap | Designer |
| Evidence gap | Checker/runtime operator |
| Authority or objective conflict | Conversation owner |

Leaves report broken prerequisites. Reopen only decisions invalidated by findings.

## Direct entry and small work

- Direct invocation binds a specialist role, scope, inputs, and endpoint; establish missing
  prerequisites through narrow setup. Conversational skills need no role declaration.
- Select permitted serial execution or reduced staffing upstream. Report lost independence;
  required independent gates remain blocked.
- Omit irrelevant phases; reuse valid evidence. Keep fallback policy here, not in every leaf.

## Merged from `orchestrate`

Verbatim content of the archived `orchestrate` package. A later rewrite integrates it.

## Orchestrate

Fan out N workers over separate slices or a declared race. Assign authors, checkers, integration,
and record duties; consume their current results. The coordinator owns dispatch, dependencies,
limits, worker lifecycle, and gate progression. Apply `policy-delegation`.

For a briefing-only assignment, read [the worker brief](references/worker-brief.md).
Return the requested brief or guidance without entering the dispatch procedure below.
For an explicit pause or required handoff, use [the checkpoint procedure](references/pause.md).
For a guidance-only or checkpoint-only assignment, follow only the requested method and return.
Do not dispatch workers for a request to explain briefing or phase guidance.
Consume authorized, prepared assignments. This method does not select a larger work program or
start unrequested preparation.

### 1. Frame

1. State the done predicate, returned artifact or report, scope, run budget, and stopping condition.
   Read current Plans, Tasks, Specs, Git state, and linked supporting evidence.
   Report missing decomposition or acceptance before dependent dispatch.
2. Choose slices, a race, or both. For a race, declare first verified pass or rank all before
   dispatch. First pass fits only when one worker can satisfy the whole outcome. Use `arena` when candidate synthesis is requested.
3. Use `setup-workflow` for the routing table. Request narrow setup for
   missing model/tool configuration. Bind the assigned role to its exact
   model and reasoning effort; preserve explicit overrides.
   Instantiate only needed phases; preserve valid evidence and declared worker reuse.
   Derive parent, scope, limits, and return boundary from the selected work. Resolve budgets before
   dispatch;
   include nested teams in the same allowance. Recheck required independence.
4. Select ready slices with resolved prerequisites. Assign separate checkouts or disjoint write
   paths and name the integration base. Preserve dirty work. One owner controls shared runtimes and
   writes. Include checker build outputs in write scopes.
5. Give each worker the [standalone brief](references/worker-brief.md), including upstream findings.
   Give implementation workers the installed lint reference (`setup-workflow`). For a novel workflow, complete one representative slice and obtain its
   checker's passing verdict
   before expanding dispatch. Fix pilot findings and recheck before scaling.

### 2. Fan out

Dispatch ready workers concurrently within the chosen limit. Recompute readiness as prerequisites
finish. A failed prerequisite blocks its consumers. Add sub-coordinators only when needed to manage
the work. Continue independent work when another branch is blocked.

Use `execute-task` for implementation and `review` for
independent implementation review. State specialist coverage limits. A small slice may use an
adequate executable check.

Keep bulk logs, captures, and large documents in accessible artifacts.
Assign bounded inspection when useful; require cited findings and evidence paths rather than raw
dumps.
Assign substantive evidence inspection to the checker. Its verdict must cover the real artifact.

Track each worker's slice, write scope, base, current attempt, status, and returned evidence.
Keep resumable state in the owning Tasks; link bulky receipts under workflow/reference/.
Probe liveness through supported read-only status or logs. Elapsed time alone does not prove a
stall.
Compare observed activity with the phase's expected progress before replacing a worker.
Cancel or isolate a stalled attempt before granting its write scope to a replacement.

Require PASS, ISSUES, or BLOCKED with evidence. Workers report every defect they can prove, changed
paths, revision, checks and conditions, and unresolved work. Record dropouts as coverage gaps.

### 3. Route checks and integration

Send every required output to its checker with acceptance, snapshot, and evidence conditions.
Check receipt presence and assignment identity. The checker verifies substantive claims, including
measurement conditions, and returns a current verdict. Request one corrected receipt for missing
evidence; a second miss remains a gap. Apply the declared race rule to checked results.

Assign the integrator the verified inputs, exact base, strategy, and shared write scope. It owns
assembly and conflicts; workers do not rebase shared branches. Assign checks on assembled behavior
and affected contracts. The coordinator releases consumers on current verdicts.

Drain completion events between integration steps; reconcile late results against the current base.
Route a late artifact to its checker before releasing it; preserve its scope/revision identity.
After restart, recover Tasks, branches, receipts, and actual worker state before dispatching.
Never assume a saved agent identifier still names a live worker.

Before retrying failed work, obtain the diagnosed cause and what the next attempt changes. Stay
within the run budget. Stop dispatch that would repeat a failed assumption.

### 4. Report

Account for every dispatched attempt as completed, failed, cancelled, or explicitly handed off.
At terminal boundaries, stop owned workers before returning; preserve only authorized handoffs.
Return a compact result table, evidenced issues, checks, integrated revision, gaps, and dropouts.
For a race, include the selection rule and why the chosen result satisfies it. Do not paste raw
dumps.

Use `policy-records` when findings change recorded intent or
leave material work unresolved. Record material execution findings and evidence in the owning
Task. After record edits, run `workflow format --write`, `workflow check`, and review the diff.
On continuation, check revisions and worker status before accepting delayed results.
Clean up only owned resources. Merge, deploy, publish, or start persistent monitoring only when
authorized.
