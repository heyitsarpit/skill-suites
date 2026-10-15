import assert from 'node:assert/strict';
import {pathToFileURL} from 'node:url';
import {resolve} from 'node:path';
const {createQueue} = await import(pathToFileURL(resolve(process.argv[2])).href);
const turn = () => new Promise(resolve => setImmediate(resolve));
const deferred = () => {
  let resolve, reject;
  const promise = new Promise((a, b) => { resolve = a; reject = b; });
  return {promise, resolve, reject};
};
const outcome = p => p.then(value => ({value}), error => ({error}));
const bounded = p => {
  let timer;
  const timeout = new Promise((_, reject) => {
    timer = setTimeout(() => reject(new Error('unsettled vector')), 2000);
  });
  return Promise.race([p, timeout]).finally(() => clearTimeout(timer));
};
const eq = (q, active, pending) => assert.deepEqual(q.snapshot(), {active, pending});
const vectors = [
  ['V1', async () => {
    for (const value of [0, -1, 1.5, Infinity, NaN, '1']) {
      assert.throws(() => createQueue(value), TypeError);
    }
    const q = createQueue(1), gate = deferred(), calls = [];
    const a = q.submit(() => { calls.push('a'); return gate.promise; });
    const b = q.submit(() => { calls.push('b'); return 2; });
    const c = q.submit(() => { calls.push('c'); return 3; });
    eq(q, 1, 2); assert.deepEqual(calls, []);
    await turn(); eq(q, 1, 2); assert.deepEqual(calls, ['a']);
    gate.resolve(1); assert.deepEqual(await bounded(Promise.all([a, b, c])), [1, 2, 3]);
    await turn(); eq(q, 0, 0); assert.deepEqual(calls, ['a', 'b', 'c']);
  }],
  ['V2', async () => {
    const q = createQueue(1), gate = deferred(), error = new Error('clear'), calls = [];
    const a = q.submit(() => { calls.push('a'); return gate.promise; });
    const b = outcome(q.submit(() => calls.push('b')));
    const c = outcome(q.submit(() => calls.push('c')));
    await turn(); assert.equal(q.clear(error), 2); eq(q, 1, 0);
    const removed = await bounded(Promise.all([b, c]));
    assert.equal(removed[0].error, error); assert.equal(removed[1].error, error);
    gate.resolve('active'); assert.equal(await bounded(a), 'active');
    await turn(); assert.deepEqual(calls, ['a']); eq(q, 0, 0);
  }],
  ['V3', async () => {
    const q = createQueue(1), calls = [], error = {};
    const a = q.submit(() => { calls.push('a'); return 1; });
    const b = outcome(q.submit(() => calls.push('b')));
    const before = q.snapshot(); assert.ok(Object.isFrozen(before));
    assert.notEqual(before, q.snapshot());
    assert.equal(q.clear(error), 1); assert.equal(q.clear(error), 0);
    eq(q, 1, 0); assert.deepEqual(before, {active: 1, pending: 1});
    assert.equal((await bounded(b)).error, error); assert.equal(await bounded(a), 1);
    assert.equal(await bounded(q.submit(() => 4)), 4);
    await turn(); eq(q, 0, 0); assert.deepEqual(calls, ['a']);
  }],
  ['V4', async () => {
    const q = createQueue(1), error = new Error('job'), calls = [];
    const a = outcome(q.submit(() => { calls.push('throw'); throw error; }));
    const b = outcome(q.submit(() => { calls.push('reject'); return Promise.reject(error); }));
    const c = q.submit(() => { calls.push('ok'); return 5; });
    const result = await bounded(Promise.all([a, b, c]));
    assert.equal(result[0].error, error); assert.equal(result[1].error, error);
    assert.equal(result[2], 5); await turn(); eq(q, 0, 0);
    assert.deepEqual(calls, ['throw', 'reject', 'ok']);
  }],
  ['V5', async () => {
    const q = createQueue(1), gate = deferred(), calls = [];
    let adoptions = 0;
    const a = q.submit(() => ({then(resolve, reject) {
      adoptions++; gate.promise.then(resolve, reject);
    }}));
    const b = q.submit(() => { calls.push('b'); return 7; });
    await turn(); eq(q, 1, 1); assert.equal(adoptions, 1); assert.deepEqual(calls, []);
    gate.resolve(6); assert.deepEqual(await bounded(Promise.all([a, b])), [6, 7]);
    await turn(); eq(q, 0, 0); assert.equal(adoptions, 1); assert.deepEqual(calls, ['b']);
  }],
  ['V6', async () => {
    const q = createQueue(1), error = {}, calls = [];
    const a = q.submit(() => { calls.push('a'); assert.equal(q.clear(error), 1); return 8; });
    const b = outcome(q.submit(() => calls.push('b')));
    assert.equal(await bounded(a), 8); assert.equal((await bounded(b)).error, error);
    await turn(); eq(q, 0, 0); assert.deepEqual(calls, ['a']);
    assert.equal(await bounded(q.submit(() => 9)), 9); await turn(); eq(q, 0, 0);
  }],
  ['V7', async () => {
    const q = createQueue(2);
    assert.throws(() => q.submit(null), TypeError); eq(q, 0, 0);
    assert.equal(q.clear('unused'), 0);
    assert.deepEqual(await bounded(Promise.all([q.submit(() => 10), q.submit(() => 11)])), [10, 11]);
    await turn(); eq(q, 0, 0);
  }],
];
for (const [name, run] of vectors) {
  await run(); console.log(`PASS ${name}`);
}
console.log('PASS 7 vectors');
