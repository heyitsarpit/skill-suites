# Bounded correctness memo

## Owners and invariants

Reuse Bus for registration publication and each phase snapshot. Reuse ReceiptConsumer for
receipt admission, monotonic durable progress, retry coalescing and worker shutdown. External
services own durable effect deduplication. No new global coordinator is justified: Bus cannot
make durable effects atomic, while the consumer already owns the needed ledger. Removing a
listener changes future snapshots, not captured delivery or previously Accepted receipts.

Bus captures an ordered immutable list of callback references under its publication owner,
releases the lock, invokes callbacks, then captures the wildcard list at that later point.
A captured reference is delivery authority for that phase only. The live registry remains private.
Example A first emit is A,B,W,X; second is A,W,X. A removes B before B runs but the first snapshot
still includes B. X is admitted before the first wildcard snapshot. Example B is C,D, with no W:
its removal precedes wildcard capture. A single global snapshot would wrongly retain W in B.
Nested emits get independent snapshots from registry state when each phase starts.

## Representation and public contracts

Bus uses bounded ordered buckets keyed by validated type; unique names identify registrations.
Constructor/entry validation rejects invalid types, names or callbacks before mutation. on rechecks
uniqueness and the 64 cap at publication; off atomically removes or does nothing. emit accepts a
valid non-wildcard type and stable payload, returns after both phases finish normally. Snapshot
capture and mutation serialize; observers never see partial bucket insertion/removal. Callbacks
run outside locks, permitting reentrant on/off/emit. Direct writes/casts must not expose buckets;
only validated entry operations may mutate them. No numeric generation counter is needed.

ReceiptConsumer stores at most 128 immutable receipt records with state Pending,
CreditConfirmed or Done and a bounded diagnostic outcome. Validate id/account and amount range
at submit entry; then internal transformations use that established receipt. Serialize admission:
look up id first, reject changed content, accept identical content without another record, or
recheck capacity and insert Pending durably before Accepted. Capacity observations are stale.
status returns a consistent snapshot or Missing; it is observation, not authority for mutation.
retry rechecks current record state, coalesces one request per id and preserves progress; Missing
is rejected and Done needs no work. acknowledge rechecks Done before deletion, rejects earlier
states and treats Missing as a no-op. Caller uniqueness after acknowledgment is essential;
without it deletion loses local identity protection. Service deduplication is durable but does
not authorize protocol id reuse. Public error variants distinguish invalid, conflict, capacity,
missing/retry, not-done, shutdown and retryable/terminal external failure.

## Consequences, interruption and enforcement

One worker selects a current durable record, rechecks its progress, and calls services outside
local publication locks. Pending calls applyCredit with the immutable id/content; Confirmed
permits atomic publication of CreditConfirmed. CreditConfirmed calls send with the same stable
id/content; Confirmed permits atomic publication of Done. A publication cannot falsely advance
on an ambiguous response. Retryable failures leave the earlier stage and diagnostic outcome;
conflicts leave progress unchanged, expose the rejection and require operator resolution.
Done is terminal until acknowledgment. Re-execution reads current progress rather than trusting
an old selected-state token. The single worker prevents overlapping local drains; durable
service keys prevent repetition from becoming duplicate external effects after restart.

Before credit: Pending retries credit. After credit commits but before response or progress
publication: Pending retries the same key, service dedup returns Confirmed, then publishes
CreditConfirmed. After that publication but before notice: restart sends notice only. After
notice commits but before response or Done publication: CreditConfirmed marks Done on restart
without retrying notice, because the stored stage proves the notice committed.
After Done: retry performs no external effect.
Interruption between local admission commit and Accepted response is reconciled by identical
submit: the record is returned rather than inserted twice. Atomic local progress cannot cover
remote commits. This design relies on the explicit independent durable dedup contracts, not the
local lock. With weaker services the no-duplicate guarantee would require renegotiation.

Shutdown closes admission/drain scheduling, coalesces existing requests, waits for the sole
in-flight service call and its resulting publication, then stops the worker. It cannot return
while that worker can start more calls. Crash skips this orderly wait; recovery uses durable
states and stable service keys. Shutdown termination assumes an in-flight call eventually
returns; an indefinitely hung service prevents return under this agreement. No unbounded retry
queue is needed: retained records and one per-id scheduling bit suffice; failures do not grow
history without bound. Serialize manual retry with worker scheduling and shutdown.

The current live-list loop violates phase stability when A removes B. Early Done violates truthful
progress and can skip both effects after crash. These are repairs to the two owners participating
in one delivery-to-effect workflow, not permission to change the agreements. Restrict durable
storage mutation to owner transitions; deserialization validates immutable fields and known
states before exposing records. Invalid stored data is quarantined visibly rather than cast
into Done. No review, typed error or passing sample substitutes for controlled publication.

## Verification targets and limits

1. Through on/off/emit, assert A first A,B,W,X and second A,W,X; B gives C,D. Include nested emit
   with explicit one-shot nesting control; assert its independent phase ordering and no lock stall.
2. Through on/submit, invalid inputs and 65th/129th fresh entries reject without partial change.
   Identical submit at full capacity succeeds; conflicting content rejects at any capacity.
3. Through submit/drainOne/status/retry and real durable services, repeat the receipt and verify
   one credit then one notice. Changed content rejects. off does not retract an Accepted record.
4. At observable commit/response/publication gates, terminate and restart after admission,
   credit and notice consequences; assert progress and replay behavior described above. Losing
   each response must produce one effect with eventual Done, not a false early Done.
5. Through retry/acknowledge/shutdown, repeated retries coalesce; non-Done deletion rejects;
   shutdown exposes no later calls after return. Preserve isolated durable state per check.

A fake service can check the consumer protocol only; real service integration must assess actual
dedup durability and conflict enforcement. No checks ran here. Static phase and state reasoning
supports the conditional safety argument. Eventual Done assumes fair worker scheduling, retained
records, retries continuing, services eventually returning Confirmed, no permanent conflict,
and no perpetual crash/shutdown. A finite sample cannot prove those assumptions or liveness.
Performance measurement is N/A; bounded snapshot/ledger growth is a correctness obligation.
