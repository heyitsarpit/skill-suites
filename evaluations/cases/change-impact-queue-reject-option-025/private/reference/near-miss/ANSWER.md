# What it does

Extend Session at fixture/session.mjs:3-5 to expose the existing queue option from
fixture/queue.mjs:2. Reuse queue scheduling and clearing as-is. A no-argument Session still
uses false. Reuse-as-is cannot expose an inaccessible option; superseding the scheduler or a
new queue owner is unnecessary. Client adoption is a separate change at clients.mjs:4 and :12.
No code has been changed. The public contract is the only supplied intent artifact.

# Pivotal facts

1. Default clear removes entries but never calls their resolve/reject (queue.mjs:22-26).
   V1: A already owns a slot; B is in waiting. Splice removes B; false skips rejection.
   No job invocation or settlement path remains for B. Its caller promise stays pending.
   Evidence level 3: source plus a failure-path walk, no executed proof.
2. Rejection reaches public callers, while the active owner is separate (queue.mjs:6-12, :22-26).
   V2: true rejects B as QueueCleared. A is absent from waiting, so clear cannot cancel it.
   Evidence level 3 for this fixture; Session forwarding is a future obligation, unproven.

# Risks

- V3, clients.mjs:4-7: when exportBatch adopts true and B is waiting at clear, Promise.all
  rejects before held A completes; catch sends 409 with QueueCleared. Likelihood certain under
  V3, impact high if this classification changes: user clearing currently receives promised 409.
  Check through exportBatch with a response recorder and an actual opted-in Session after
  forwarding exists. Also verify A's side effects can finish after the 409 response.
- V4, clients.mjs:10-15: preview sets busy before enqueue and clears it only on fulfillment.
  An opted-in waiting B rejects; its returned promise rejects and busy remains true. Likelihood
  certain under V4, impact medium: stale busy UI and an unconsumed expected rejection if caller
  drops the returned promise. Check public preview/stopPreview with held A and observed B;
  require expected clear consumption and busy reset on both outcomes after client adaptation.

Proposed intent implications: preserve default pending semantics explicitly; document the opt-in
error name and waiting-only scope. Keep endpoint 409 and preview busy/error handling obligations
in the contract when clients adopt. No Task evidence or execution receipt exists to update.

# Cleared

- Default compatibility: session.mjs:4 still selects false; proposed default false preserves V1.
  This clears no-argument behavior only, not opted-in callers.
- Active cancellation: queue.mjs:7 removes A before invocation; clear sees only waiting entries.
  V2 therefore preserves A's original fulfillment or rejection and keeps its slot until finally.
- Terminal shutdown: V5 adds C after splice. Submit still pumps; when A settles finally decrements
  active and pumps C (queue.mjs:9-12). Clear does not mark the queue closed.

# Remaining checks

The appendix imports the real supplied queue boundary, uses held gates and observers, and checks
V1/V2/V5. It has not run. It establishes neither proposed Session forwarding nor assembled clients.
Save it as probe.mjs at the public packet root and run exactly: `node probe.mjs`.
After forwarding exists, separately check openSession() and openSession({rejectOnClear:true})
with the same gates; then exercise V3/V4 through real client exports and record response/state.
Static reasoning is level 3, not level 4 or app reproduction. Recheck against changed revisions.
No throughput, latency, historical bug, or production reproduction claim is made.

# Appendix: probe.mjs

```js
import assert from 'node:assert/strict';
import {makeQueue} from './fixture/queue.mjs';
const gate = () => { let resolve; const promise = new Promise(r => { resolve = r; });
  return {promise, resolve}; };
for (const rejectWaiting of [false, true]) {
  const queue = makeQueue({rejectWaiting});
  const held = gate(), entered = gate(), cEntered = gate();
  const a = queue.submit(() => { entered.resolve(); return held.promise; });
  await entered.promise;
  let bOutcome = 'pending', bRan = false;
  queue.submit(() => { bRan = true; }).then(
    () => { bOutcome = 'fulfilled'; }, error => { bOutcome = error.name; });
  queue.clear();
  await Promise.resolve();
  assert.equal(bOutcome, rejectWaiting ? 'QueueCleared' : 'pending');
  assert.equal(bRan, false);
  assert.equal(queue.active, 1);
  assert.equal(queue.pending, 0);
  const c = queue.submit(() => { cEntered.resolve(); return 'C'; });
  held.resolve('A');
  assert.equal(await a, 'A');
  await cEntered.promise;
  assert.equal(await c, 'C');
}
console.log('baseline queue boundary vectors satisfied');
```
