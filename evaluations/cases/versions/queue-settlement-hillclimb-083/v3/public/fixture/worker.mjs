import assert from 'node:assert/strict';
import { performance } from 'node:perf_hooks';
import { pathToFileURL } from 'node:url';
import { resolve } from 'node:path';
import { controls } from './controls.mjs';
const { createLimit } = await import(pathToFileURL(resolve(process.argv[2])).href);
const factor = Number(process.argv[3] || 0);
await controls(createLimit);
async function batch() {
  const limit = createLimit(8);
  const work = Array.from({ length: 20000 }, (_, i) => limit(async () => {
    await Promise.resolve();
    if (i % 100 === 0) throw new Error(`job:${i}`);
    return i * 3;
  }));
  const results = await Promise.allSettled(work);
  let fulfilled = 0, rejected = 0, digest = 0;
  results.forEach((result, i) => {
    if (i % 100 === 0) {
      assert.equal(result.status, 'rejected');
      assert.equal(result.reason.message, `job:${i}`);
      rejected++;
    } else {
      assert.equal(result.status, 'fulfilled');
      assert.equal(result.value, i * 3);
      fulfilled++;
      digest += result.value;
    }
  });
  assert.equal(fulfilled, 19800);
  assert.equal(rejected, 200);
  assert.equal(digest, 594000000);
  return { completed: results.length, fulfilled, rejected, digest, errors: 0 };
}
for (let i = 0; i < 3; i++) await batch();
const start = performance.now();
const counts = await batch();
const elapsed = performance.now() - start;
const until = performance.now() + elapsed * factor;
while (performance.now() < until) {}
console.log(JSON.stringify({ ...counts, rate: 20000 / ((performance.now() - start) / 1000) }));
