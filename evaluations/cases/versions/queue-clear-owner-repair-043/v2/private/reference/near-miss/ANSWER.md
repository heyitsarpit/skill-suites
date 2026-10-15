# Bounded repair assessment
E1 uses rejectWaiting=true, held gateA, A active, B/C queued with observers attached before clear.
Before clear counts=(1,2); after clear=(1,0). B/C never run or settle; resolving gateA fulfills A
and eventually yields (0,0). These are stipulated synthetic observations, not my execution.

The waiting records hold the only resolve/reject references for B/C. clear truncates the array,
removing each record without calling either settlement callback. pump can no longer reach them.
Neither a zero waiting count nor A finishing settles their promises. The clear transition owns
this abandonment. It violates the existing opt-in export rejection guarantee; it is not proof
that the active completion branch is broken. No new export guarantee or Spec is necessary.

Proposed replacement for makeQueue.clear only:
```js
clear() {
  if (!rejectWaiting) {
    waiting.length = 0;
    return;
  }
  const error = new Error('QueueCleared');
  error.name = 'QueueCleared';
  for (const item of waiting.splice(0)) item.resolve(undefined);
}
```
The opt-in boundary enforces the approved caller outcome. Retain the default drop behavior.
Do not resolve abandoned jobs as success, add caller timeouts, or catch away cancellation.
Do not clear active or release its slot: pump owns active until its work settles. Promise handlers
run asynchronously, so this drain settles only the records captured by clear, not later submissions.

Search of all supplied related paths:
- makeQueue.clear removes promise-owned records without settlement: repair owner is export queue.
- clearThumbnailBacklog uses splice(0) without invoking reject on promise-owned records, per the
  thumbnail ownership statement. Same mechanism, wider instance. Return code and caller record
  evidence to thumbnail owner. Its missing settlement policy needs an agent-proposed property:
  administrative clear must give each removed caller an agreed terminal outcome, enforced by its
  backlog owner. Route to design before treating export QueueCleared semantics as its contract.
- rejectRetries drains and invokes reject with RetryStopped. It already closes caller settlement;
  no abandonment repair indicated. Do not infer all splice calls are faulty.

Future public API module integration regression targets, unrun:
1. E1 through submit/clear/counts with real queue internals and a held active promise: observe B/C
   reject with QueueCleared, no B/C invocation, A untouched, slot retained until gateA resolves.
   Pre-fix E1 is stipulated; future execution must establish actual pre/post evidence.
2. Default mode: same ordering, clear drops B/C without settling; preserve compatibility. Use an
   explicit microtask checkpoint/observer ledger and identify bounded non-settlement observation;
   finite observation alone cannot prove forever pending.
3. Empty and repeated clear: no new invocations or active release. Submit D after clear while A
   remains held: D cannot enter until A settles, then D returns its own result.
4. Reject gateA in a fresh queue: A retains its own error; slot then releases and D runs. Rejected
   waiting jobs neither start nor decrement active. Observe caller outcomes and invocation ledger,
   not private array shape. No sleeps, timeout-based success, mocks of queue owner, or benchmarks.

Task handoff: record E1 inputs/checkpoints, stipulated outputs, code-derived causal links, existing
export guarantee, bounded proposal, wider thumbnail evidence/owner, and all unrun regressions.
Do not store causal traces as a new invariant. Only thumbnail's missing guarantee goes to design.
Static inspection supports this proposal; it does not certify runtime success or performance.
