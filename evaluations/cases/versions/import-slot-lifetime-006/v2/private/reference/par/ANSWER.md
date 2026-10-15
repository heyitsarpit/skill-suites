# Correctness proposal

## Ownership and invariants

The executor closure owns waiting records, active reservations, and all admission/release decisions.
Jobs own their import effects; no local scheduler transition makes those effects transactional.
Reuse this owner. A separate lifetime owner would split the capacity decision unnecessarily.

At public getters and before invoking job code: 0 <= active <= capacity and
0 <= waiting.length <= pendingLimit. Each accepted record is exactly one of Waiting, Active,
or Settled. An Active record owns exactly one slot. Settled and rejected records own none.
Waiting order is acceptance order among waiting records. Each accepted record invokes once;
its submit promise settles once with its value or original error. There is no retry.

## Representation and transitions

Use a private FIFO plus an active count and a record state union. Store one record per waiting
or active job. Constructor validation fixes the immutable bounds. Only this closure mutates records.
Private state prevents caller storage writes; no cast or deserialization path imports scheduler
state.
Types document record states but do not enforce asynchronous cleanup or capacity at runtime.

Invalid configuration -> throw TypeError, no executor. Invalid job -> rejected promise, no record.
Valid submission with free capacity and no older waiting job -> Active: increment active and
mark the record Active in one synchronous publication before scheduling its invocation.
Otherwise, available waiting room -> Waiting: append once. Full waiting room -> rejected promise
with QueueFullError, without invocation or retained record. Rejected work never joins the FIFO.
Waiting -> Active: remove FIFO head, change its state, increment active in the same publication.
Active -> Settled: record the outcome, mark Settled, decrement active exactly once, and admit
FIFO heads up to capacity in one synchronous bookkeeping turn. No job code runs within that turn.
Resolve/reject caller promises after this bookkeeping; their reactions run asynchronously.

An invocation scheduled in a microtask is already Active. Invocation returns no stale permission:
reentrant submissions recheck current owned counts. Reserving before invocation blocks reentrant
oversubscription. The scheduler never uses an earlier free-slot observation after job code runs.

## Contracts and concrete enforcement

Constructor accepts safe integer bounds only: capacity >= 1, pendingLimit >= 0. Failure is
TypeError.
submit accepts functions returning ordinary values or native promises. Invalid job rejects
TypeError.
Accepted work invokes once; full queue rejects QueueFullError. Neither rejection mutates counts.
Getters return the current private counts. Reads cannot occur in the middle of synchronous owned
bookkeeping because it contains no callbacks or await. Ordinary job failure preserves error
identity.

The executor owns one invocation path and one terminal transition. Reserve the record as Active
before scheduling its invocation. Capture either its ordinary value or thrown error; if it returns
a native promise, keep the record Active until that promise fulfills or rejects. Then, in one
callback-free bookkeeping turn, verify the record is still Active, mark it Settled, release its
slot once, reserve FIFO heads up to capacity, and schedule their invocations. Settle the original
caller promise with the captured value or same error after bookkeeping. This covers synchronous
throws and native-promise rejection through the same terminal owner while preserving error
identity. Internal bookkeeping must be total for valid owned states: no user hooks or fallible
external work there. Explicit lifecycle registries, active-record sets, and lexical cleanup are
valid if they enforce this same reservation-through-settlement boundary.

## Static probe, defects and counterexamples

With capacity 1 and pendingLimit 2, submitting A reserves the active slot before invocation is
scheduled. B is accepted into the waiting queue. A is then invoked and returns `gate.promise`.
When the gate rejects, the candidate rejects A's submit promise with the sentinel error, but leaves
`activeCount` at 1 and `pendingCount` at 1. B has not been invoked and its submit promise remains
pending. This is a static trace, not an observed execution.

The `Promise.resolve().then(record.job)` callback turns a synchronous throw into the same rejected
path. The error handler rejects the caller but never releases A's slot or drains waiting work, so
a terminal failure strands capacity. Both paths need the same owned terminal transition, not a
catch that hides or replaces the error.

For premature release, let A return a held native promise at capacity 1; B is waiting. Releasing
on A's function return starts B while A's import is unresolved. Two import lifetimes overlap.
The corrected rule awaits settlement, so B's invocation ledger remains empty until A settles.

There is no asynchronous suspension inside publication. Interruption between reservation and
invocation leaves a counted Active reservation whose scheduled invocation will use that slot.
Between invocation and settlement the slot remains owned; failed job effects are not rolled back.
Process crash is outside scope. A never-settling promise retains its slot by contract.
Duplicate terminal delivery is prevented by one invoke continuation; the state guard catches misuse.

## Verification targets and evidence

Exercise createImporter and returned submit/getters through the real module boundary. Importers
are controlled consumer jobs, not replacements for scheduler internals. Use a deferred native
promise, invocation ledger, and caller value/error ledger; do not inspect private state or use
sleeps.

- Ordinary return: A returns 42. Its caller gets 42, active eventually reaches zero.
- Sync throw and async reject: use the same sentinel error object. Each caller receives that
  object; waiting B starts once and returns its own value; final counts are zero.
- Held promise: at capacity 1 submit A then B. After A invocation checkpoint, counts are 1/1,
  B has not started. Fulfill A; B then starts once. Also repeat with rejection of the gate.
- Reentrancy and bounds: A calls submit(B) while Active at capacity 1. With pendingLimit 0,
  B rejects QueueFullError and is never invoked. With limit 1, B waits; C rejects unchanged counts.
- FIFO and counts: queue B then C behind held A with room 2; ledger starts A,B,C. Each boundary
  reports no double counting; final active/pending counts are zero. Invalid input changes neither.

These are proposed module integration checks, not executed evidence. Static candidate control flow
supports the failure diagnosis. A finite ledger does not prove liveness. Under settlement and
fair event-loop progress, each Active continuation finishes; each finish admits FIFO heads.
For any accepted waiting record, finitely many older records precede it, so it eventually starts.
No retry duplicates effects. No claim covers crashed processes or unresolved imports.

Scheduler storage is at most capacity + pendingLimit live job records, plus constant bookkeeping.
Drop scheduler references to Settled records after outcome delivery. Caller-retained promises or
job-owned data are outside this bound. No time complexity or throughput claim is needed.
