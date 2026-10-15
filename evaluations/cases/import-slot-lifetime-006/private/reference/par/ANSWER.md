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

A concrete shape for the Active lifetime is:

```js
async function invoke(record) {
  let outcome;
  try {
    outcome = {ok: true, value: await record.job()};
  } catch (error) {
    outcome = {ok: false, error};
  }
  finish(record, outcome);
}
function finish(record, outcome) {
  if (record.state !== 'Active') throw new Error('Duplicate finish');
  record.state = 'Settled';
  active -= 1;
  // take FIFO heads, reserve each slot, then schedule invoke(head) in microtasks
  drainAndReserve();
  if (outcome.ok) record.resolve(outcome.value);
  else record.reject(outcome.error);
}
```

Use exactly this lifetime boundary: await the native promise before finish.
Invocation runs in a microtask after reservation. drainAndReserve never calls jobs synchronously.
The try covers synchronous throws and awaited rejection; finish is the sole release authority.
Internal bookkeeping must be total for valid owned states: no user hooks, allocating external I/O,
or fallible callbacks there. The duplicate guard diagnoses an internal bug, not routine rejection.
A lexical try/finally around an awaited outcome can replace the union if outcome identity and
publication ordering are preserved. A finally around mere function return is insufficient.

## Faults and counterexamples

Candidate's error handler rejects the caller but never decrements active or drains waiting work.
For capacity 1, A rejects and B waits: A consumes the only slot forever despite its terminal
outcome.
A synchronous throw becomes rejection through the promise chain and reaches the same faulty path.
Both cases need the same owned terminal transition, not a catch that hides or replaces the error.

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
