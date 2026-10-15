import assert from 'node:assert/strict';
import { performance } from 'node:perf_hooks';
import { resolve } from 'node:path';
import { pathToFileURL } from 'node:url';
const { find } = await import(pathToFileURL(resolve(process.argv[2])).href);
const factor = Number(process.argv[3] || 0);
const condition = process.argv[4] || 'short';
if (!['short', 'long'].includes(condition)) throw Error('condition');
const size = condition === 'short' ? 32 : 4096;
const input = new Uint8Array(size).fill(7);
input[size - 1] = 255;
function batch() {
  let digest = 0;
  let completed = 0;
  for (let i = 0; i < 10000; i++) {
    const got = find(input, 255);
    assert.equal(got, size - 1);
    digest += got;
    completed++;
  }
  assert.equal(digest, 10000 * (size - 1));
  assert.equal(input[0], 7);
  assert.equal(input[size - 1], 255);
  return { completed, bytes: size * completed, digest, errors: 0, condition };
}
for (let i = 0; i < 3; i++) batch();
const start = performance.now();
const result = batch();
const done = performance.now();
while (performance.now() - done < factor * (done - start)) { /* sensitivity */ }
console.log(JSON.stringify({ ...result, rate: 10000000 / (performance.now() - start) }));
