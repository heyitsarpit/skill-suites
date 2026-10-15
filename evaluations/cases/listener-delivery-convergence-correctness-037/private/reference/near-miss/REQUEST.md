# Delivery and retry correctness memo

Use code-correctness to return a bounded design memo, without implementation or execution.
Return owners, invariants, representation, public operation contracts, enforcement, and
verification targets. Include exact derived callback sequences for the supplied examples,
interruption/retry reconciliation, and progress assumptions. No Spec files or commands needed.

## Agreed emitter contract

Existing Bus owns private registration state. Only public on(type, name, callback),
off(type, name), and emit(type, payload) can access it. Names are unique within a type.
Event types are nonempty strings other than '*'; '*' is accepted only by on/off.
Callbacks are synchronous, total and return normally; process termination is considered below.
Registration order is delivery order. on rejects duplicate names and a 65th registration per
bucket without changes. off removes the matching registration, or is a no-op if absent.
Each operation publishes its registry decision consistently. No callback runs under a lock.
emit snapshots type listeners before invoking them. After those callbacks return, it snapshots
wildcard listeners and invokes each with type and payload. Mutation does not change an already
captured phase, but applies to future phase snapshots and future emits. Nested emits take their
own phase snapshots. There is no cancellation of an already selected callback.

Example A: initially tick=[A,B], wildcard=[W]. On every invocation A records A, removes B,
and adds wildcard X if absent. B records B. W records W. X records X. Emit tick twice.
Example B: initially tick=[C,D], wildcard=[W]. C records C and removes W. D records D.
Emit tick once. These examples are synthetic specifications, not recorded execution traces.

## Consumer agreement

ReceiptConsumer is an existing durable owner; use it rather than inventing another coordinator.
It exposes submit(receipt), drainOne(), status(id), retry(id), and acknowledge(id).
A receipt has validated immutable id, account, and positive integer amount <=10000.
Different content for an existing id must be rejected. Capacity is 128 durable records, including
Done records; at capacity reject new ids, allow identical existing ids. acknowledge removes only
Done records. Once acknowledged, callers must never reuse that id; uniqueness is a caller
precondition. submit atomically stores Pending before returning Accepted; a durable record
contains the immutable receipt plus monotonic progress. retry only requests continued draining;
it cannot overwrite progress. status returns Missing, Pending, CreditConfirmed or Done.

Draining applies two ordered external consequences: credit account, then send receipt notice.
CreditService.applyCredit(id, account, amount) durably deduplicates identical id/content, returns
Confirmed after commit, rejects conflicting content, and can lose the response after commit.
NoticeService.send(id, receipt) independently durably deduplicates identical id/content,
returns Confirmed after commit, rejects conflicts, and can lose the response after commit.
These guarantees survive our process restart. Network failure is retryable and ambiguous.
External calls cannot participate in the consumer's local transaction.
Process may terminate after any external commit or local progress publication.
Restart retains committed local records. Progress must never claim an unconfirmed consequence.
No duplicate credit or duplicate notice is permitted while the id remains in this protocol.
Credit must be confirmed before notice is attempted. Recovery must eventually reach Done under
stated fairness/service assumptions; no time bound is promised. There is one drain worker,
one external request in flight, and no background task after owner shutdown returns.
Shutdown prevents new draining and waits for the in-flight call and progress publication; a
process crash is distinct. Manual retry is bounded to one pending request per id; repeated calls
coalesce. Drain failures preserve records and expose the last ambiguous/rejected outcome.

Bus callbacks may call submit, but registration removal never revokes Accepted receipts.
The Bus promises in-process phase delivery only: crashing between callbacks may skip callbacks;
re-emitting may repeat callbacks. There is no durable replay guarantee for Bus itself.
A saved registration handle is not authority to cancel a receipt. An earlier capacity observation
is not admission authority; submit must recheck current capacity under its publication owner.

## Assess the current proposal

The team proposes iterating live listener lists and marking Done locally before external calls,
claiming the local lock prevents duplicates. Explain the violated contracts and repair their
respective enforcement boundaries. Preserve the agreed behavior rather than weakening it.
Assess value validation, stale evidence, direct-storage escape hatches, per-bucket/receipt bounds,
shutdown and interruption after each consequence. Derive public-interface verification vectors
for A/B, invalid input/capacity, repeated/changed receipts, ambiguous credit/notice responses,
and recovery/shutdown. Explain what static reasoning establishes and what future checks must
observe. Performance measurement is N/A; root-cause reasoning applies to the proposal only.
