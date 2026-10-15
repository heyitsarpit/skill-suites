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
