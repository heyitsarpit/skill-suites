# Bounded correctness memo

The existing Registry is the sole shared-state and generation authority. It owns admission,
publication and retirement. Workers own callback execution outside Registry locking. Callers own
receipt lifetime after return. Sharing is required by the equal-key contract; separate ownership
cannot remove it. A second cache adds a competing authority with no benefit.

Use a private map from validated Key to Running{id, completionCell, callerCount}; each opaque leader
handle binds its Registry, key, ID and cell identity. Each opaque receipt references that cell.
The cell is a one-shot Pending | Done(immutable Result), not independent result/ready flags.
A bounded fanout primitive supports at most three receipt registrations per cell and a reliable
one-shot notification. All Registry writes and admission decisions use one mutex. Readers wait
through the cell's synchronized publication protocol. Cells are not stored in a completed registry.
Why: a mapped Running cell represents exactly one in-flight invocation; retirement and Done happen
in the same Registry decision. Old receipts retain their cell, never look up a reused key.

Invariants: at most two map entries; at most three admitted callers per mapped generation;
one callback per active key; no release observes Pending; result and key retirement are jointly
published; stale handles cannot affect a current entry; IDs never wrap; Registry retains no
completed
cell. The map owner enforces shared facts, validated constructors enforce key/result validity, and
private opaque identities plus runtime rechecking enforce authority. Types alone cannot prove a
handle is still current.

admit validates key before taking the mutex. Under the mutex, check for an existing key first:
if callerCount is three return CallerLimit unchanged; otherwise increment it and return Follower
with that cell. For an absent key, if map size is two return KeyLimit; if lastID is 255 return
GenerationExhausted. Otherwise allocate lastID+1 after checking, insert a fresh Pending cell with
callerCount=1, and return Leader with its handle and receipt. The leader may then invoke work
outside
the mutex. Errors create no receipt, ID, map entry or callback. Expected hash-map lookup is O(1);
key processing is bounded by 64 bytes. No unbounded retry or pending-admission queue exists.

finish first validates Result and returns InvalidResult unchanged if invalid. Under the mutex,
recheck Registry identity, key, ID and exact cell identity against the current map entry. On
mismatch
return Stale unchanged. On match, delete its matching map entry, unlock briefly, then set the cell
to Done(result)
in a separate publication. Prepare bounded notification work inside that boundary; unlock before
releasing registered waiters. Return Published. No consumer may observe an admitted new generation
while its predecessor's cell is still Pending. The publication protocol provides release/acquire
visibility of Done to wait. Result freezing is construction, not a later mutable reference write.

wait accepts only an opaque receipt from this Registry, awaits its one-shot cell notification
without
the Registry mutex, and acquires Done to return the exact value or error. A call beginning after
publication can read Done immediately. A call beginning earlier must atomically register or recheck
Done so publication between inspection and registration cannot lose its wakeup. Result errors are
shared unchanged and finish still retires the key. No callback, wait or consumer notification occurs
inside the mutex.

Registry roots contain at most two cells and at most six receipt registrations while running.
Publication clears notification registrations and drops the map reference. In-flight notification
work is bounded per finish and must be consumed before finish returns. Completed receipt/result
storage is caller-owned; retained caller receipts can grow caller memory but not Registry roots.
Each result is at most 4096 bytes. IDs use a scalar; exhaustion rejects new work instead of reuse.

Attacks: deserialization, casts and direct mutation cannot construct handles/receipts through the
public API; modules keep constructors and mutable map private. Unsafe FFI or reflection bypassing
that boundary is unsupported, not magically blocked. A previously valid leader handle loses current
authority at retirement: runtime identity recheck rejects it. Repeating finish returns Stale and
cannot erase successor work. Interruption before publication changes nothing; after publication the
result remains Done. Delivery must be reliable for eventual completion; crash recovery is excluded.
No external effect exists to reconcile, and worker panics/cancellation are not guaranteed to finish.

Exact outcomes:
1. A=Leader(1), B=C=Follower(1), D=CallerLimit; finish=Published; waits all "ok";
   E=Leader(2), not a cache hit.
2. A=Leader(1), B=Leader(2), C=Follower(1), D=KeyLimit. Two active keys, three callers.
3. A=Leader(1), first finish=Published; B=Leader(2); old finish=Stale;
   B finish=Published; wait(A)="old", wait(B)="new".
4. At the specified pause just before consumer release, Done and key retirement have already
   published and the mutex is unlocked. The competing admit is Leader(2), never Follower(1).
   Every generation-1 wait returns "ok". An already parked waiter resumes after notification;
   a waiter that has not yet parked can acquire Done earlier. Its return may precede or follow
   the competing admit; no permitted ordering exposes Pending/default data.
5. Empty key=InvalidKey; A=Leader(1); oversized finish=InvalidResult with A still running;
   valid finish=Published; wait(A)="ok".
6. All 255 admissions are Leaders with IDs 1..255 and finishes Published. Final new admission is
   GenerationExhausted. Map and notification registrations are empty; no completed cells are rooted;
   lastID=255. No wrap, retry or callback occurs for the rejected new key.

Verification targets are future checks, not runs. Drive the real admit/finish/wait boundary with
controlled worker and notification gates, recording admission role, generation, finish status,
result bytes/error identity and callback starts. V1 checks fanout, CallerLimit and fresh work;
V2 checks join precedence and KeyLimit; V3 checks stale completion isolation; V4 gates publication
and delivery, checking Leader(2) at the specified pause and old-wait return ordering; V5 checks
rejected
input preserves work; V6 checks exhaustion and lack of Registry-owned completed roots via production
resource diagnostics. Include error Result sharing in V1. Do not replace Registry with a behavior
mock. Liveness assumes callbacks eventually finish normally, mutex acquisition is fair, consumers
are scheduled and notification delivery completes. Sequence samples check safety but do not prove
fairness or eventual completion. No execution, performance measurement or cancellation claim exists.
