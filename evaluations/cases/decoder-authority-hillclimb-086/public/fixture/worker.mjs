import assert from 'node:assert/strict';
import { performance } from 'node:perf_hooks';
import { resolve } from 'node:path';
import { pathToFileURL } from 'node:url';
import { valid, corrupt } from './corpus.mjs';
const { decode } = await import(pathToFileURL(resolve(process.argv[2])).href);
const factor = Number(process.argv[3] || 0);
const good = Uint8Array.from(valid[4].bytes);
const bad = Uint8Array.from(corrupt[3]);
function batch() {
  let completed = 0;
  let rejected = 0;
  let digest = 0;
  for (let i = 0; i < 100; i++) {
    if (i < 90) {
      const out = decode(good);
      assert.deepEqual([...out], valid[4].out);
      assert.deepEqual([...good], valid[4].bytes);
      digest += out.reduce((sum, byte) => sum + byte, 0);
    } else {
      assert.throws(() => decode(bad), /corrupt/);
      assert.deepEqual([...bad], corrupt[3]);
      rejected++;
    }
    completed++;
  }
  assert.equal(digest, 10800);
  assert.equal(rejected, 10);
  return { completed, valid: 90, rejected, digest, encodedBytes: 5870, errors: 0 };
}
for (let i = 0; i < 3; i++) batch();
const start = performance.now();
const counts = batch();
const done = performance.now();
while (performance.now() - done < factor * (done - start)) { /* sensitivity */ }
console.log(JSON.stringify({ ...counts, rate: 100000 / (performance.now() - start) }));
