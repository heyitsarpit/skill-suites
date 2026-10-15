# Composition proposal

Flow: submit(Job) → queued or reserved Submission → scheduled invocation → adopted result →
settlement publication → next FIFO admission. Reuse the supplied stateless invoke function;
it normalizes synchronous throw and promise adoption. It cannot decide admission or own slots.

## Correctness handoff before composition

Introduce AdmissionQueue as the sole owner of waiting FIFO, active reservations and completion
transitions. The sketch has no existing authority for these coordinated facts. The caller owns
business sequencing; invoke owns no mutable state; the borrowed scheduler owns callback delivery.
Separate owners for waiting and active counts would require coordinated publication without value.

Represent each accepted submission as one private record in Waiting, Reserved, Running or Settled.
Queue membership exists exactly in Waiting; slot membership exists exactly in Reserved or Running.
Active is derived from slot membership; pending from FIFO length. Do not synchronize shadow
counters.
Invariants: active ≤ 2, pending ≤ 4, one invocation and settlement per accepted submission,
FIFO admission, no external callback during admission publication, and no slot release before the
adopted result settles. Remove a waiting record and reserve its slot in one synchronous publication
before scheduling. JavaScript single-threaded synchronous transitions serialize reentrant submits.
The scheduler never invokes inline; user jobs run after publication. Mark Running before invocation.

A completion handler owns release. It observes the public promise adopting the normalized promise,
publishes Settled and removes its slot exactly once, then drains FIFO into available slots.
The public promise adopts the result and immediately triggers release before result settlement.
No cleanup requires caller attachment of handlers. Internal rejection observation is not suppression
of the caller's rejection. Runtime records become unreachable after settlement bookkeeping.
Reserve in FIFO order even when a newly submitted job finds space. QueueFull does not mutate state.
Bounded admission rejects a submission only if it must wait and four jobs already wait.

Correctness enforcement: controlled private transitions and derived observations enforce cardinality
and membership. A per-record terminal guard prevents duplicate completion publication. Promise
normalization handles thrown jobs and thenable rejection; standard adoption determines settlement.
Scheduler totality/exact-once/asynchrony is a public dependency assumption, not established by
types.
This design has no liveness guarantee for never-settling jobs. A job awaiting work it submitted into
its own saturated queue can deadlock; no cancellation or hidden extra capacity is introduced.

## Concerns and authoritative protocols

AdmissionQueue is a capability and composite: it controls reservation and FIFO state. invoke is a
transformer of invocation semantics, not a second queue owner. Scheduler is a borrowed capability.
Submission is the immutable meaning of one accepted job/result relationship. Job<T> is shared
unchanged between submit and invoke; it establishes callable arity, not termination or success.
Submission's public Promise<T> establishes eventual adoption of that job's outcome, not a slot fact.
QueueObservation {active,pending} establishes a consistent snapshot at observe's publication point;
it is immutable and may become stale immediately. Runtime membership stays private. QueueFull is
one authoritative admission error; job failures retain their original causes unchanged because the
caller explicitly needs them. No equivalent per-layer job or observation shapes are needed.

## Operation contracts

createQueue(schedule): input borrowed Schedule; returns Queue; fails none under declared scheduler
assumptions; needs the injected scheduler and standard promise/microtask semantics. Queue owns its
records for its lifetime; caller owns the scheduler. Constants two/four are queue contract facts.

submit<T>(job): input Job<T>; returns Promise<T>; fails QueueFull for rejected admission or the
original job rejection/throw for accepted work; needs queue state, invoke and injected Schedule,
all supplied internally. It reserves before scheduling, retains through settlement, never invokes
rejected jobs, and accepts reentrant calls under the same FIFO and capacity rules. There are no
other exposed admission stages for the caller to coordinate.

observe(): input none; returns immutable QueueObservation; fails none; needs owned state. A single
synchronous read derives both fields consistently. Consumers cannot alter membership through it.

invoke<T>(job): input Job<T>; returns normalized Promise<T>; fails original thrown/rejected cause;
needs standard Promise semantics. No slot authority or resource lifetime. It calls the job once.

Schedule(callback): input callback; returns void; fails none by supplied assumption; needs borrowed
host microtask service. Asynchronous exactly-once eventual delivery is its lifetime contract.

Completion is an internal operation: input record and settled outcome; returns no public value;
fails none in bookkeeping; needs queue state. It publishes terminal membership removal once and
admits the next waiting jobs. No raw scheduler or slot handle escapes.

Whole Queue contract exposes submit and observe with the channels above. The consumer needs only
Schedule at construction, not invoke, FIFO, slot release or completion observers. The composite
supplies its parts and owns their internal obligations. Job failure is already the caller's required
vocabulary; QueueFull distinguishes no invocation from accepted job failure. Preserve cause
identity.

## Caller policy and closure

Export: input render job and upload factory; returns uploaded artifact; fails QueueFull or original
render/upload cause; needs Queue. Owns ordering; no retry unless explicitly selected by that caller.

```ts
const rendered = await queue.submit(render);
const uploaded = await queue.submit(() => upload(rendered));
return uploaded;
```

Thumbnail: input thumbnail job and reportFailure sink; returns thumbnail on success, otherwise
reports once and rethrows; fails QueueFull, original job cause, or ReportingFailed retaining both
job cause and sink cause; needs Queue and caller-owned sink. No retries.

```ts
try { return await queue.submit(thumbnail); }
catch (cause) {
  try { await reportFailure(cause); }
  catch (sinkCause) { throw new ReportingFailed(cause, sinkCause); }
  throw cause;
}
```

A caller can branch on QueueFull before choosing any retry; queue does not encode that policy.
Execution descriptions add no inspection/simulation/alternate-runtime value in this bounded slice.
Use Job directly; do not introduce a public reserve/run/release orchestration protocol.

## Boundary review and proposed observations

Depth: Queue hides coherent admission authority, not stages callers must coordinate. Replacement:
a ring FIFO can replace an array without caller changes. Knowledge: private record state and
promise observer wiring remain internal. Control: render-before-upload and thumbnail failure policy
stay visible at callers. Protocol: Job and QueueObservation have producer-independent meaning.
Closure: callers need not read internal completion contracts. Facts: observation is point-in-time,
submission result is adoption, reservation lifetime is enforced by completion observation.
Sharing: no layer-local equivalent shapes. Reader effort: one state owner, one stateless invocation
boundary and mechanical scheduler wiring; no pass-through manager class or synchronized flags.

Propose public ledger checks: before callbacks A/B active=2, C pending=1; while A's adopted promise
is held C has zero invocations. After A resolves, C becomes admitted exactly once and public result
matches its settlement. Rejection and synchronous throw also release once while preserving cause.
With two held and four waiting, G rejects QueueFull and its ledger remains empty; waiting order
stays C,D,E,F. Reentrant H joins behind older waiters without active exceeding two. An observation
is a snapshot only. Test the documented saturated self-await deadlock as a limitation, not progress.

Unresolved ownership: none within these assumptions. Cancellation/shutdown would require revisiting
owner operations and record lifetime before composition; they are outside this proposal. Scheduler
assumption enforcement belongs to its provider. These are reasoning targets; no checks were run.
