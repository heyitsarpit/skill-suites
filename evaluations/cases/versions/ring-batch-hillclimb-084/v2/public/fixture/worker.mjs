import assert from 'node:assert/strict';
import { performance } from 'node:perf_hooks';
import { resolve } from 'node:path';
import { pathToFileURL } from 'node:url';
const { build, lookup } = await import(pathToFileURL(resolve(process.argv[2])).href);
const factor = Number(process.argv[3] || 0);
const nodes = Array.from({ length: 256 }, (_, i) => `n${i}`);
const position = (node, replica) => Number(node.slice(1)) * 32 + replica;
function batch() {
  let completed = 0;
  let positions = 0;
  let digest = 0;
  for (let generation = 0; generation < 8; generation++) {
    const ring = build(nodes, 32, position);
    assert.equal(ring.keys.length, 8192);
    assert.equal(ring.owners.size, 8192);
    for (let i = 0; i < 8192; i++) {
      assert.equal(ring.keys[i], i);
      assert.equal(lookup(ring, i), `n${Math.floor(i / 32)}`);
      digest += i;
    }
    positions += ring.keys.length;
    completed++;
  }
  assert.equal(digest, 268402688);
  return { completed, positions, digest, errors: 0 };
}
for (let i = 0; i < 3; i++) batch();
const start = performance.now();
const result = batch();
const done = performance.now();
while (performance.now() - done < factor * (done - start)) { /* controlled slowdown */ }
const elapsed = performance.now() - start;
console.log(JSON.stringify({ ...result, rate: 8000 / elapsed }));
