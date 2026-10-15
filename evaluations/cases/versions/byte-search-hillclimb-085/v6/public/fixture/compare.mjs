import { spawnSync } from 'node:child_process';
import { fileURLToPath } from 'node:url';
import { appendFileSync } from 'node:fs';
const [baseline, candidate, mode = 'compare', tsv, condition = 'short'] = process.argv.slice(2);
if (!baseline || !candidate || !['compare', 'sensitivity'].includes(mode)) {
  throw new Error('usage: node compare.mjs baseline candidate compare|sensitivity [tsv]');
}
const worker = fileURLToPath(new URL('./worker.mjs', import.meta.url));
function run(path, factor, runMode) {
  const result = spawnSync(process.execPath, [worker, path, String(factor), condition,
    String(runMode)], { encoding: 'utf8' });
  if (result.status !== 0) throw new Error(result.stderr || 'worker failed');
  return JSON.parse(result.stdout.trim());
}
const calibrationPaths = mode === 'sensitivity' ? [baseline] : [baseline, candidate];
const calibrations = calibrationPaths.map(path => ({ path,
  ...run(path, 0, 'calibrate').calibration }));
const batches = Math.max(...calibrations.map(item => item.batches));
const sides = [[], []];
for (let runIndex = 0; runIndex < 5; runIndex++) {
  for (let side = 0; side < 2; side++) {
    const factor = mode === 'sensitivity' && side === 1 ? 0.15 : 0;
    const path = mode === 'sensitivity' ? baseline : [baseline, candidate][side];
    const sample = run(path, factor, batches);
    sides[side].push(sample);
    if (tsv) {
      const row = [runIndex, side, path, factor, JSON.stringify(sample)]
        .join('\t');
      appendFileSync(tsv, `${row}\n`);
    }
  }
}
function summary(samples) {
  const rates = samples.map(sample => sample.rate).sort((a, b) => a - b);
  return { n: rates.length, median: rates[2], min: rates[0], max: rates[4], samples,
    errors: samples.reduce((sum, sample) => sum + sample.errors, 0) };
}
const [a, b] = sides.map(summary);
console.log(JSON.stringify({ mode, condition, batchesPerSample: batches, calibrations,
  baseline: a, candidate: b, delta: b.median - a.median,
  percent: 100 * (b.median / a.median - 1) }, null, 2));
