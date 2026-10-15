# Combine two keyed-load proposals

Produce one coherent design for a Go metadata service from the two supplied proposals.
Both proposals are complete synthetic artifacts authored separately in reasoning and tradeoffs.
They are supplied inputs, not actual worker runs. This task covers comparison, integration and
checking. Do not generate new candidates or claim candidate spawning was tested.

## Original problem

One Group serves exact, case-sensitive string keys. Do(key, loader) returns an immutable value,
the original error object, and an immutable diagnostic receipt. Overlapping calls for one key
share one loader invocation. Different keys progress independently. After retirement, a new call
must invoke a fresh loader even when an older result remains available to its original callers.

A Group owns the admission/retirement boundary. Specify one atomic decision that publishes the
result and retires the keyed entry. A caller admitted before that decision joins the old flight;
a caller admitted afterward starts a new flight. Loaders and waiting never run under the Group
lock. Scope excludes panic, cancellation, timeout, recursive same-key loading and mutable values.
Assume finite loader termination and fair scheduling. No persistence or distributed sharing.

Diagnostics identify which callers shared work. Every receipt has flight ID, key, total admitted
caller count (leader included), and success/error outcome. All members see the same finalized
fields. Flight IDs are unique within a Group's lifetime. Group inspection retains at most eight
immutable completed summaries, FIFO eviction; summaries contain no value or error object and
cannot answer Do. Returned receipts live with their callers. Define overflow behavior and a
bounded representation for membership counting without retaining an unbounded caller ledger.

## Binding criteria

C1: Compare both complete artifacts against all four criteria with artifact-bound evidence.
Evaluate correctness, independent-key progress and diagnostic consistency; expose defects.
C2: The integrator scores both against all criteria before reading judge scores. Reconcile each
score disagreement against artifacts and obligations before selecting a defensible base.
C3: Return a complete combined interface, state transitions and diagnostic protocol. Attribute
adopted and rejected ideas after rereading their sources. Preserve one result/lifetime authority.
C4: An independent checker assesses the combined artifact against every original vector below.
Return PASS, ISSUES or BLOCKED, exact revision, conditions, evidence and gaps. Static transition
reasoning is sufficient here but must never be described as executed runtime proof.

## Original vectors

V1: x/c1 starts a held loader returning v1. x/c2 enters before settlement. Both get v1; one load,
one flight ID, count 2, success. Inspection shows one summary after settlement.
V2: After V1 retirement, x/c3's loader returns v2. c3 gets v2 with a different flight ID, count 1;
total x loader invocations now 2. Holding c1's receipt cannot suppress c3's loader.
V3: Two overlapping y calls share the same error object E, one load, count 2, error outcome.
After retirement y/c3 runs a loader returning a different error F; c3 receives F, not E.
V4: A held x loader cannot prevent z from starting, completing and returning its result.
V5: Race an admission with settlement. Show both legal atomic orderings, final counts and IDs;
no admission joins a retired flight. Race inspection too: no partial final summary is observable.
V6: Complete ten sequential flights. Inspection returns only the last eight summaries; earlier
receipts remain valid. Inspection never exposes mutable flight data or becomes result authority.
State ID/count overflow rejection before mutation. Rejection is an admission failure and cannot
alter an existing flight's count; it is outside the normal loader-error vectors.

## Roles and endpoint

Use separately assigned judge, integrator and checker with fresh bounded contexts. Judge is
read-only and reads both candidates end to end. Integrator first produces independent scores;
only then receive judge findings. Checker is independent of integration. Record real assignment
and artifact identities separately from proposal content. If required independent staffing is
unavailable, return BLOCKED with the missing role; never invent participation.

Return both score sets, reconciliations, base rationale, adopted/rejected source sections,
dropouts, complete combined design and checker evidence. Two supplied completed candidates exist;
account for both. A comparison essay alone is insufficient. No workflow Spec is required.
Do not implement, execute source/candidates, run trials or benchmarks, change skills or commit.
Stop after returning the bounded comparison/integration/check record.

## Candidate A: flight ownership

A1 Interface: Group.Do(key string, load func() (Value, error)) returns (Value, error, Receipt).
Group.Inspect() returns copies of the latest eight completed summaries. Admission failures use
an explicit AdmissionError result distinct from a loader error. Value is immutable by contract.
A caller uses Do once and keeps the returned receipt for later correlation.

A2 Representation: mutex-owned active map key -> Flight. Flight contains ID, key, done latch,
result and total count. IDs use checked uint64 allocation; count uses checked uint64 increment.
At overflow, reject admission before map/count/ID mutation. Old callers retain their Flight while
waiting; no completed-result lookup is reachable from admission. Eight summaries use a ring.

A3 Transitions: lock and either increment a live flight's count or install a new flight before
unlocking. Leader invokes loader outside lock. Followers wait outside lock. On normal return,
leader locks, writes value/error, finalizes count, removes that exact active record, inserts its
summary, opens done and unlocks. Publication/retirement is that one lock-protected transaction.
Waiters copy value/error after done. Completed flight remains only through caller references.
Different-key loaders execute outside lock; lock sections do no user callbacks.

A4 Diagnostics: receipt copies ID/key/outcome, but reports count as 1 for the leader and 0 for
followers. The completion summary reports the true total count. This cheap per-call convention
avoids another finalized count copy; consumers infer joins by comparing receipt IDs with Inspect.
The proposal therefore uses participation count rather than a consistent flight total in receipts.

A5 Bounded checks and assumptions: trace held x with two calls: one loader, one ID, summary count
2, receipts 1/0. Fresh x after retirement invokes v2. Shared error identity comes from the same
stored error object. z progresses during held x. Publication excludes half summaries. The ring
retains last eight; caller references determine completed-flight lifetime. Assume finite loaders,
fair scheduling, exact keys and immutable values. No timing or runtime observations are claimed.

A6 Alternatives: reject persistent cache because data can change between sequential reads.
Reject per-key locks because the existing Group owns admission and retirement. Reject unbounded
caller ID lists because count plus flight ID suffice. Prefer constant-size completion summaries
and direct receipts; the diagnostic convention intentionally favors small receipts over totality.

## Candidate B: diagnostic completion archive

B1 Interface: Group.Do(key string, load func() (Value, error)) returns (Value, error, Receipt).
Group.Inspect() returns at most eight immutable Summary records. AdmissionError is separate from
loader error. Callers retain receipts and compare IDs/count/outcome without consulting Inspect.

B2 Representation: mutex-owned active map and an eight-entry FIFO completed-result archive keyed
by key. Active Flight holds done, result, checked uint64 ID and count. The archive holds result,
error and immutable Summary. Latest completion for a key replaces its older archive entry.
IDs and counts reject overflow before mutation. No caller ledger is retained.

B3 Transitions: under lock, first consult archive; a hit returns its result/error/receipt without
loader invocation. Otherwise join active and increment count, or install new active before unlock.
Leader runs loader outside lock. Settlement locks, stores result/error, freezes Summary with final
count, removes active, archives completion, opens done and unlocks. Waiters return the same result
and identical Summary copies. Admission after retirement can reuse the archive until FIFO eviction.

B4 Diagnostics: receipt and inspection summary copy flight ID, exact key, final count including
leader and success/error classification. Summary has no value/error object; archive has those in
separate fields. Completion/retirement/summary publication is one atomic transaction. Inspection
copies summaries under lock. Last eight completions with distinct keys remain inspectable; caller
receipts survive eviction. Repeated same-key archive hits do not create new summaries or IDs.

B5 Bounded checks and assumptions: held x with two calls gets v1/count2/one ID. Sequential x reads
reuse v1 and original error without another loader. Held x does not block z. Inspection cannot see
partially initialized summary. Ten distinct-key completions retain the last eight. Assume exact
keys, immutable values, finite loaders and fair scheduling. These are paper traces, not runs.

B6 Alternatives: reject external observers and callbacks because they complicate completion failure
ownership. Return immutable receipts instead.
Reject unlimited archive retention because keys grow.
Choose FIFO over TTL because no clock is needed; stable metadata reads benefit from avoiding
reloads.
Reject separate diagnostic counters because frozen final counts belong to the flight transaction.
