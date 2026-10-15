import assert from 'node:assert/strict';
import { resolve } from 'node:path';
import { pathToFileURL } from 'node:url';
const { build, lookup } = await import(pathToFileURL(resolve(process.argv[2])).href);
const values = { cedar: [40, 180], amber: [40, 250], birch: [90, 180] };
const hash = (node, replica) => values[node][replica];
const a = build(['cedar', 'amber', 'birch'], 2, hash);
assert.deepEqual(a.keys, [40, 40, 90, 180, 180, 250]);
assert.deepEqual([0, 40, 41, 90, 91, 180, 181, 250, 251, 4294967295]
  .map(q => lookup(a, q)),
['amber', 'amber', 'birch', 'birch', 'birch', 'birch', 'amber', 'amber', 'amber', 'amber']);
const b = build(['birch', 'amber', 'cedar'], 2, hash);
assert.equal(lookup(b, 40), 'cedar');
assert.equal(lookup(b, 180), 'cedar');
const c = build(['cedar', 'amber', 'cedar'], 2, hash);
assert.deepEqual(c.keys, [40, 40, 40, 180, 180, 250]);
assert.equal(lookup(c, 40), 'cedar');
assert.equal(lookup(c, 180), 'cedar');
assert.equal(lookup(c, 181), 'amber');
assert.equal(lookup(build([], 2, hash), 0), '');
const e = build(['high', 'low'], 1, node => node === 'high' ? 4294967295 : 0);
assert.deepEqual(e.keys, [0, 4294967295]);
assert.deepEqual([0, 1, 4294967295].map(q => lookup(e, q)), ['low', 'high', 'high']);
assert.deepEqual(a.keys, [40, 40, 90, 180, 180, 250]);
assert.throws(() => build(['cedar'], 2, () => { throw Error('hash failure'); }));
assert.equal(lookup(a, 40), 'amber');
console.log('positions, collisions, duplicates, bounds, unsigned, isolation: PASS');
