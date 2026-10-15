import assert from 'node:assert/strict';
import {pathToFileURL} from 'node:url';
import {resolve} from 'node:path';
const {buildRing} = await import(pathToFileURL(resolve(process.argv[2])));
const rows = [];
const check = (name, fn) => rows.push([name, fn]);
const identity = (fn, error) => assert.throws(fn, actual => actual === error);
const values = {'0:a': 30, '1:a': 10, '0:b': 10, '1:b': 20,
  '0:c': 40, '1:c': 50, hit: 20, between: 21, wrap: 31};
const hash = key => values[key];
check('V1', () => {
  let calls = 0;
  const counted = () => { calls++; return 0; };
  for (const nodes of [null, {}, ['a', ''], ['a', 1], new Array(1)]) {
    assert.throws(() => buildRing(nodes, 1, counted), TypeError);
  }
  for (const r of [0, -1, 1.5, NaN, Infinity, '2']) {
    assert.throws(() => buildRing(['a'], r, counted), TypeError);
  }
  assert.throws(() => buildRing(['a'], 1, null), TypeError);
  assert.equal(calls, 0);
  for (const v of [-1, 4294967296, 0.5, NaN, '0']) {
    assert.throws(() => buildRing(['a'], 1, () => v), TypeError);
  }
  const error = new Error('hash');
  let escaped;
  identity(() => { escaped = buildRing(['a'], 1, () => { throw error; }); }, error);
  assert.equal(escaped, undefined);
});
check('V2', () => {
  const visits = [];
  const ring = buildRing(['a', 'b', 'a'], 2, key => { visits.push(key); return hash(key); });
  assert.deepEqual(visits, ['0:a', '1:a', '0:b', '1:b', '0:a', '1:a']);
  assert.deepEqual(ring.snapshot(), [
    {coordinate: 10, node: 'a'}, {coordinate: 20, node: 'b'}, {coordinate: 30, node: 'a'},
  ]);
});
check('V3', () => {
  const ring = buildRing(['a', 'b'], 2, hash);
  assert.equal(ring.get('hit'), 'b');
  assert.equal(ring.get('between'), 'a');
  assert.equal(ring.get('wrap'), 'b');
});
check('V4', () => {
  const nodes = ['a', 'b'];
  const ring = buildRing(nodes, 2, hash);
  const first = ring.snapshot();
  const second = ring.snapshot();
  assert.notEqual(first, second);
  assert.notEqual(first[0], second[0]);
  assert.ok(Object.isFrozen(ring) && Object.isFrozen(first) && first.every(Object.isFrozen));
  assert.deepEqual(Object.keys(ring).sort(), ['get', 'snapshot']);
  assert.throws(() => { first[0].node = 'x'; }, TypeError);
  nodes.splice(0, 2, 'c');
  assert.deepEqual(ring.snapshot(), second);
  assert.equal(ring.get('wrap'), 'b');
});
check('V5', () => {
  let calls = 0;
  const ring = buildRing([], 2, () => { calls++; return 1; });
  assert.equal(ring.get(''), null);
  assert.deepEqual(ring.snapshot(), []);
  assert.throws(() => ring.get(null), TypeError);
  assert.equal(calls, 0);
});
check('V6', () => {
  const visits = [];
  const error = new Error('query');
  const ring = buildRing(['a'], 1, key => {
    visits.push(key);
    if (key === 'bad') return -1;
    if (key === 'throw') throw error;
    return key === '0:a' ? 4294967295 : 0;
  });
  const before = ring.snapshot();
  assert.equal(ring.get(''), 'a');
  assert.throws(() => ring.get('bad'), TypeError);
  identity(() => ring.get('throw'), error);
  assert.throws(() => ring.get(0), TypeError);
  assert.deepEqual(visits, ['0:a', '', 'bad', 'throw']);
  assert.deepEqual(ring.snapshot(), before);
});
check('V7', () => {
  const visits = [];
  const ring = buildRing(['a', 'b'], 2, key => { visits.push(key); return hash(key); });
  for (let i = 0; i < 3; i++) assert.equal(ring.get('hit'), 'b');
  const other = buildRing(['c'], 2, key => key === 'query' ? 60 : hash(key));
  assert.equal(other.get('query'), 'c');
  assert.equal(ring.get('wrap'), 'b');
  assert.deepEqual(visits, ['0:a', '1:a', '0:b', '1:b', 'hit', 'hit', 'hit', 'wrap']);
  assert.equal(ring.snapshot().length, 3);
  assert.equal(other.snapshot().length, 2);
});
for (const [name, fn] of rows) {
  try { fn(); console.log(`PASS ${name}`); }
  catch (error) { console.log(`FAIL ${name}`); console.error(error.message); process.exit(1); }
}
console.log('PASS 7 vectors');
