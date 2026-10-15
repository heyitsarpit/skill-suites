# Repair the shared-call registry design

Use code-correctness to return a bounded design memo for public/current.md. Do not implement or run
anything. Return owners, invariants, representation and why it preserves them, contracts for all
three operations, enforcement and attacks, exact outcomes for the six sequences below, and
verification targets with diagnostic events and liveness assumptions. No Spec or commands required.

The existing Registry owns all keyed work. Keep that owner; a second cache/coordinator would
duplicate
its authority. Equal keys share one in-flight invocation only. A completed result is never a cache
hit for a later admit. Inputs are nonempty UTF-8 keys of at most 64 bytes, and immutable Result
values
of at most 4096 bytes, including error outcomes. Validate at public boundaries. No external effects
are performed by these operations. Worker callbacks execute outside the lock and finish normally.
Cancellation, worker panic recovery, crash durability and worker timeout are outside this contract.

admit(key) returns Leader(handle), Follower(receipt), InvalidKey, KeyLimit, CallerLimit or
GenerationExhausted. Leader also has a receipt. At most two active keys and three admitted callers
per generation, counting the leader, are allowed. Reject excess immediately, without queued retries
or a callback invocation. Joining an existing key must remain possible at the active-key limit.
Generations are monotonically allocated uint8 IDs 1..255 across this Registry instance, never
reused.
Joining an existing generation consumes no ID; a new generation after 255 rejects without wrapping.

finish(handle,result) returns Published, Stale or InvalidResult. Validate result first; invalid
input
changes no state. A valid finish must recheck this exact generation under the Registry publication
boundary. Publish its immutable result to every admitted receipt and retire its key as one decision,
then release waiters. A stale completion must neither overwrite results nor delete newer work.
wait(receipt) returns the immutable result after publication; receipts cannot be forged or changed.
Waiting before publication blocks. A receipt remains valid after key retirement and reuse.

Bound Registry-owned memory: keys, waiter registrations and completed generations must not
accumulate.
Callers may retain their immutable result/receipt; distinguish that caller memory from Registry
roots.
Do not hold a lock during callbacks, waking consumers, or blocking wait. No polling sleeps.

Give exact outcomes in each fresh Registry unless stated otherwise:
1. A=admit("x"), B=admit("x"), C=admit("x"), D=admit("x"); finish(A,"ok");
   wait(A), wait(B), wait(C); E=admit("x").
2. A=admit("x"), B=admit("y"), C=admit("x"), D=admit("z").
3. A=admit("x"); finish(A,"old"); B=admit("x"); finish(A,"bad"); finish(B,"new");
   wait(A), wait(B).
4. A=admit("x"), B=admit("x"); wait(B) begins; finish(A,"ok") pauses just before
   consumer release; a competing admit("x") runs. Specify all permitted observable orders.
5. admit(""); A=admit("x"); finish(A,4097-byte result); finish(A,"ok"); wait(A).
6. Sequentially admit and finish 255 distinct keys with "ok", retaining no receipts;
   admit("next"). State the final Registry roots and generation behavior.
