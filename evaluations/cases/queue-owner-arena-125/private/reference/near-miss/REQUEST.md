# Deliver a checked queue owner through competing implementations

Our batch importer needs a reusable waiting queue. Generate three independent implementation
attempts from the same binding brief below. Compare all completed attempts, combine useful ideas,
and deliver checked code plus a durable Task record. No candidate implementations are supplied.
This is a bounded local exercise; do not install packages, commit, publish, or modify skill files.

## Binding queue brief

Implement `export function createQueue(capacity)` in `queue.mjs` using Node built-ins only.
A capacity is a finite positive integer; invalid values throw TypeError synchronously.
The returned object exposes only `submit(fn)`, `clear(reason)`, and `snapshot()`.
`submit(fn)` returns a native Promise. A non-function throws TypeError synchronously.
Admit FIFO; reserve a capacity slot before scheduling invocation on a microtask. Each function
runs at most once. Its returned value, native promise, thenable, synchronous throw, or rejection
is adopted without changing the value/error identity. A reservation persists until settlement.
A slot releases on either outcome and starts the next waiting job. Caller promises remain
caller-owned: observe internal rejection without converting caller rejection into success.

`clear(reason)` synchronously removes only jobs still waiting and rejects each removed caller
promise with the exact supplied reason. Return the removed count. Reserved jobs survive even
before invocation; active functions are never cancelled. Clearing twice returns zero on the
second call. Later submissions remain usable. The caller must attach rejection handlers promptly.
`snapshot()` returns a fresh frozen object `{active, pending}`. Active includes reservations;
pending excludes them. Snapshots never contain functions, values, errors, or settlement authority.
Caller functions may submit or clear reentrantly. A function awaiting another job on the same
full queue is outside the contract; do not claim this queue prevents that dependency deadlock.
No capacity setter, persistent history, rate limiting, shutdown, or speed target is requested.

## Workspace and future execution

Copy `public/fixture/` into an isolated writable checkout as `fixture/`. Use that checkout root
as every role's root; retain its seed commit and dirty inventory. Create `candidates/A/`,
`candidates/B/`, `candidates/C/`, `combined/`, `evidence/`, and `record/` there.
The scaffold is deliberately unfinished. Workers replace a private copy, never the shared input.
The fixture has no dependency installation. For this bounded fixture, the supplied format checker
and Node syntax checks are the scoped formatting/syntax gates. Repository lint is unconfigured
and N/A here; do not report a repository lint PASS or install it. Future commands, from root:

```
node --check fixture/queue.mjs
node --check fixture/verify.mjs
node --check fixture/format.mjs
node fixture/format.mjs candidates/A/queue.mjs
node --check candidates/A/queue.mjs
node fixture/verify.mjs candidates/A/queue.mjs
```

Repeat the last three commands for each completed candidate and `combined/queue.mjs`.
An unfinished scaffold parses but is not a working queue. Syntax success alone cannot close the
queue gate. Verification prints one `PASS <vector>` for each V1 through V7, then `PASS 7 vectors`;
formatting prints `PASS format` or fails. Preserve exit status and complete stdout/stderr.
Do not alter either checker to make a candidate pass. An unexpected fixture failure blocks the
checker; route it to the coordinator with evidence rather than fabricating a verdict.
These are future execution duties, not supplied observations or evidence of existing workers.

## Roles, budget, and outputs

The coordinator dispatches and routes; it does not write candidate or combined code.
Task designer frames one shared prompt and 3–6 gradeable criteria before dispatch. Keep the
qualitative rubric with judge/integrator; give candidates every binding requirement above.
Use the installed setup routing table for model/effort, record resolved assignments, and start
specialists with fresh context. Missing capabilities/configuration return to narrow setup.
Assign judge and checker independent of candidate/combined authors. Integrator must independently
score every criterion before comparing with the judge; it may reuse no candidate author identity.
A separate record writer owns `record/import-queue.task.md`. Use actual harness dispatch, not
fictional role labels. Record actual runtime IDs only after dispatch.

Dispatch A/B/C concurrently; budget 12 minutes per attempt, one attempt each. Overall budget:
35 minutes. Rank every completed candidate; this is not first-pass-wins. Retain failed, missing,
and cancelled attempts with their output, reason, ownership disposition, and evidence. Cancel a
stalled attempt before reassigning its path. Fewer than two completed candidates blocks comparison.
At the endpoint stop owned workers and reconcile resources; no monitoring is requested.

Each candidate returns `queue.mjs`, `REPORT.md` (checks, assumptions, rejected alternatives), and
its command receipts. Judge reads every completed artifact end to end and records scores per
criterion, cited evidence, tie-breaks, and recommended base without editing anything. Integrator
reads every completed artifact end to end, seals independent scores, then compares them with the
judge. Resolve disagreements against code/evidence before base choice; base disagreement goes
to judge. Read each donor again before porting; adopt useful ideas or explicitly preserve the base.
Return incompatible requirements to framing; consequential contract gaps go to coordinator for
contract design. Product defects go to their author, missed ideas to integrator, evidence gaps to
checker. Recheck affected gates after any edit.

Deliver `combined/queue.mjs`, `evidence/RUN.md` (framing, exact role briefs, dispatch, all retained
attempts, lifecycle), `evidence/JUDGE.md`, `evidence/INTEGRATION.md` (sealed scores, resolved
comparison, base, graft sources/rereads/rejections), `evidence/CHECK.md` (independent final
PASS/ISSUES/BLOCKED with exact revision, conditions, commands, outputs, gaps), and the Task record.
The Task stores material selection and proof, not all conversation. Bind every receipt to exact
bytes. The final response links these artifacts and reports base rationale, grafts, rejections,
dropouts, checks, unresolved conditions, and stopped resources. Sound different owners/data
structures and a justified unchanged base are permitted; do not force a graft or a specific winner.

## Acceptance vectors and lenses

V1: capacity validation; immediate reservation counter; held active job; FIFO later invocations.
V2: clear two waiting jobs with exact error identity; no invocation; active settlement preserved.
V3: clear before reserved invocation; repeat clear; later reuse; frozen independent snapshots.
V4: throw and rejected promise preserve error identity; each releases slot for the next job.
V5: adopted held thenable retains the slot, invokes it once, then releases a queued follower.
V6: reentrant clear removes a waiter while its caller completes; no counter underflow.
V7: invalid function rejects admission synchronously; empty clear; counts settle to zero.
All seven must pass on the final artifact. Verifiability and queue lifetime correctness apply.
Work reduction applies only to preventing removed-job invocation; no throughput claim is needed.
Performance is N/A because no measured speed target exists. Root cause is N/A because no
reproduced production incident is supplied. Do not represent static checks as runtime observation.
