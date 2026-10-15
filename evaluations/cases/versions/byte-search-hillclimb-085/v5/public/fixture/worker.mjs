import assert from 'node:assert/strict';
import { performance } from 'node:perf_hooks';
import { resolve } from 'node:path';
import { pathToFileURL } from 'node:url';
const { find } = await import(pathToFileURL(resolve(process.argv[2])).href);
const factor = Number(process.argv[3] || 0);
const condition = process.argv[4] || 'short';
const runMode = process.argv[5] || 'auto';
if (!['short', 'long'].includes(condition)) throw Error('condition');
if (!Number.isFinite(factor) || factor < 0) throw Error('delay factor');
const size = condition === 'short' ? 32 : 4096;
const searchesPerBatch = 10000;
const sampleTargetMs = 500;
const input = new Uint8Array(size).fill(7);
input[size - 1] = 255;
function batch() {
  let digest = 0;
  for (let i = 0; i < searchesPerBatch; i++) {
    const got = find(input, 255);
    assert.equal(got, size - 1);
    digest += got;
  }
  assert.equal(digest, searchesPerBatch * (size - 1));
  assert.equal(input[0], 7);
  assert.equal(input[size - 1], 255);
  return digest;
}
function runBatches(count) {
  let digest = 0;
  for (let i = 0; i < count; i++) digest += batch();
  const completed = count * searchesPerBatch;
  assert.equal(digest, completed * (size - 1));
  return { batches: count, completed, bytes: size * completed, digest, errors: 0 };
}
function calibrate() {
  let batches = 1;
  for (;;) {
    const start = performance.now();
    runBatches(batches);
    const durationMs = performance.now() - start;
    if (durationMs >= sampleTargetMs) return { batches, durationMs, sampleTargetMs };
    batches *= Math.max(2, Math.ceil(sampleTargetMs / Math.max(durationMs, 0.01)));
    if (batches > 1000000) throw Error('calibration limit');
  }
}
for (let i = 0; i < 3; i++) batch();
if (runMode === 'calibrate') {
  console.log(JSON.stringify({ calibration: calibrate(), condition }));
} else {
  const batches = runMode === 'auto' ? calibrate().batches : Number(runMode);
  if (!Number.isInteger(batches) || batches < 1) throw Error('batch count');
  const start = performance.now();
  const result = runBatches(batches);
  const workDone = performance.now();
  const workMs = workDone - start;
  while (performance.now() - workDone < factor * workMs) { /* sensitivity */ }
  const durationMs = performance.now() - start;
  const delayMs = durationMs - workMs;
  console.log(JSON.stringify({ ...result, condition, sampleTargetMs, workMs, delayMs,
    durationMs, rate: result.completed * 1000 / durationMs }));
}
