---
name: policy-delegation
description: >-
  How to hand work to another agent: hand over installed skill paths, write a standalone brief,
  keep checks independent, separate write scopes, and verify results from evidence. Apply whenever
  a playbook or skill delegates work to a subagent or another session.
metadata:
  kind: policy
  applies: [principle-claim-only-what-you-checked, policy-authority]
---

# Delegation

Do bounded work yourself when you can. Delegate when work benefits from parallel slices, an
independent check, or a capability you lack. A role label or a checklist is not a delegated
worker; use the harness's tools to start a real one.

## Hand over paths, not names

Workers often cannot find a skill by name, or find the wrong copy. Resolve paths yourself.

1. Find the installed skills root: the folder that contains this package's folder,
   such as `.agents/skills/` or `.claude/skills/` in the project.
2. For each skill the worker needs, add `<skills-root>/NAME/SKILL.md`.
3. Read that skill's `metadata.applies` and add the path of each listed principle and policy. Do
   the same for each package you add, until no new packages appear.
4. Tell the worker to read every listed file before starting, and to report any it could not read.
5. Tell the worker that any other package named in backticks lives beside these, at
   `<skills-root>/NAME/SKILL.md`, and to read it when a step calls for it.

Use the project's installed copy, never a source checkout elsewhere: setup writes project
configuration into the installed copy.

## Write a standalone brief

Start each worker with fresh context (in Codex, `fork_turns: none`). It must be able to work without
your chat history. Use [the brief template](references/worker-brief.md). Give it the goal, scope and
write paths, inputs from records, method paths, acceptance and checks, budget, unresolved questions,
and the return boundary. Record inputs are paths to Plans, Tasks, and Specs, not summaries. Omit
irrelevant phases and reuse evidence that is still valid for the same revision and conditions. The
worker must still follow every constraint in its assigned skills; the brief adds to them, never
replaces them.

## Roles

| Role | Does | Does not |
|---|---|---|
| Author | Produces the assigned artifact and self-checks it | Accept its own work |
| Checker | Judges artifacts and evidence; returns a verdict | Edit what it reviews or weaken expectations |
| Investigator | Collects evidence and findings | Change product code |
| Coordinator | Dispatches, tracks, routes results, advances on verdicts | Do the substantive work it routes |

Use a coordinator only when work fans out. One agent may hold compatible roles; say so. A
coordinator may do specialist work itself when no worker holds it. To take over work already
assigned, first cancel or stop that worker, then record the reassignment, so two agents never own
the same write scope. A required independent check runs in a fresh context and never by the author.
Self-checks do not satisfy a required independent check. If independence is lost, report it and keep
that check open.

## Keep write scopes separate

- Give each worker a separate checkout or disjoint write paths, and name the integration base.
- One owner controls each shared artifact, branch, runtime, or Git operation.
- Checks that clean or rebuild the same output share a write scope. Serialize or isolate them.
- Preserve existing uncommitted work. Include checkers' build outputs in their write scopes.

## Models

Read `setup-workflow`'s recorded model preferences when choosing a worker's model. Preserve explicit
overrides from the user. When nothing is recorded, inherit the current model.

## Consume results

- Before waiting on a batch, confirm within a minute of starting the first worker that it is
  running and producing activity (tool calls or log lines), because a worker that never starts
  looks exactly like a slow one.
- Require PASS, ISSUES, or BLOCKED with evidence: changed paths, revision, checks and conditions,
  and unresolved work.

- Ask once for missing evidence. If it is still missing, record the gap in the owning Task.
- After integrating the workers' changes, run the checks on the integrated version.
- Bound every command's time, and never wait on background work that has no bound.
- Never run a command that reads standard input without feeding it. A shell tool's input may stay
  open, and the command then waits for ever.
- Before each wait, check for stray processes your workers started and stop them by exact process
  id, after confirming their parent chain. Never stop the user's own processes or anything by name.
- Elapsed time alone does not prove a stall. Compare activity with expected progress.
  Cancel or isolate a stalled attempt before giving its write scope to a replacement.
- After a restart, recover records and actual worker state before dispatching.
  Never assume a saved worker identifier still names a live worker.

## Route failures

| Failure | Return to |
|---|---|
| Missing tool, model, or delegation capability | The user, with the setup gap |
| Product defect | The author |
| Contract or design gap | The Spec or design owner |
| Evidence gap | The checker |
| Authority or objective conflict | The user |

Product questions go to the user; route the answer back to the author who records it. Reopen
only decisions that findings invalidate. When delegation is unavailable, run the work serially
yourself, report the lost independence, and keep required independent checks open. Establish a
missing prerequisite with a narrow `setup-workflow` run, not a full setup.

Before retrying failed work, get the diagnosed cause and what the next attempt changes.
Do not repeat a failed assumption.

## Fan out and stop

- To run several slices in parallel, follow [the fan-out procedure](references/fan-out.md).
- To stop or hand off running work, follow [the pause procedure](references/pause.md).
  A pause is not completion.
