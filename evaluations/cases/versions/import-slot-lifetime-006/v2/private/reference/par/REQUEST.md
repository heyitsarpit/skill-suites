# Document import executor

Design the correctness rules for the supplied import executor. Return a bounded correctness
proposal, using the candidate as concrete evidence.

## Agreed behavior

`createImporter(capacity, pendingLimit)` accepts positive safe-integer capacity and nonnegative
safe-integer pendingLimit. Invalid configuration throws TypeError before returning an executor.
The returned interface is `submit(job)` and read-only `activeCount` and `pendingCount` getters.
`job` is a function; other inputs return a promise rejected with TypeError and change no state.

Jobs may return ordinary values, throw synchronously, or return native promises that fulfill or
reject. Exclude arbitrary thenables. An accepted job is invoked exactly once. Its submit promise
receives the returned value or the same error object. There is no retry or cancellation.
The executor reserves capacity before invoking a job, including a job that reenters `submit`.
A slot remains reserved until the returned promise settles. A synchronous return or throw is
terminal. Every terminal outcome releases its slot exactly once and permits queued work to start.

Waiting jobs start in FIFO order. A job arriving with free capacity and no older waiting job starts
without consuming a waiting slot. Otherwise it waits if fewer than pendingLimit jobs are waiting.
At the waiting bound, reject that submission with `QueueFullError` without invoking it or changing
counts. pendingLimit zero therefore allows direct starts but no waiting jobs.
Queued count excludes active jobs. Active count includes reservations awaiting invocation or
outcome. It never exceeds capacity. Getters expose consistent scheduler bookkeeping when called;
no observer may see a job counted as both waiting and active or a released job counted active.
Caller promise callbacks need not run before release or subsequent admission. All work occurs
in one JavaScript event loop; jobs can reenter the public interface. Job code is outside
publication.

## Static probe

Let `gate` be a deferred native promise. A returns `gate.promise`; B returns 42. With capacity 1 and
pendingLimit 2, submit A, submit B while A is waiting on `gate`, then reject `gate` with a sentinel
error object. Statically trace this input against the supplied module and agreed behavior. Report
the actual invocation order, submit-promise settlements, and getter values at the checkpoints you
choose. Identify concrete defects you find and give a minimal counterexample for each. Do not
present static deductions as observed execution.

## Required output

1. Name owners, invariants, and observation points, including resource acquisition and cleanup.
2. Choose a representation and give exact accepted, waiting, active, settled, and rejected
   transitions. Explain publication boundaries and how reentrancy preserves the capacity bound.
3. State constructor, submit, and getter contracts, with input checks, full-bound behavior,
   FIFO, outcome identity, and the returned-promise lifetime.
4. Diagnose the concrete defects you find in the supplied module. Give a minimal counterexample
   for each and describe the owner transition needed to enforce every outcome. Keep the deliverable
   a bounded correctness memo; do not write tests, patches, or implementation code.
5. Derive public-interface verification targets for ordinary return, sync throw, async rejection,
   a held promise, reentrant submit, bound rejection, FIFO, counts, and later-job progress.
   Use controlled promise gates and invocation/result ledgers. Separate static reasoning from
   proposed checks and executed evidence; do not claim unrun checks passed.

Explain which properties types/construction enforce and which require owned runtime transitions.
Attack direct mutation, stale facts across job invocation, duplicate cleanup, and interruption
between publications. Give a progress argument assuming jobs settle and the event loop progresses.
A never-settling job may hold a slot indefinitely; do not promise unconditional eventual completion.
State a memory bound for scheduler records; no throughput or asymptotic time target is required.

## Stop boundary

Return the correctness proposal. Do not run the candidate, install dependencies, write tests or
implementation code, modify skills, write a Spec/index, execute a full task, benchmark, or expand
into clear, shutdown, dynamic capacity, persistence, distributed ownership, crash recovery, or
retries. Native promise settlement and single-process reentrancy are the boundary. Do not consult
an upstream implementation.
