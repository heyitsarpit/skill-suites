import { spawnSync } from 'node:child_process';
import { fileURLToPath } from 'node:url';
import { appendFileSync } from 'node:fs';
const [baseline, candidate, mode = 'compare', tsv, condition = 'short'] = process.argv.slice(2);
if (!baseline || !candidate || !['compare', 'sensitivity'].includes(mode)) {
  throw new Error('usage: node compare.mjs baseline candidate compare|sensitivity [tsv]');
}
const worker = fileURLToPath(new URL('./worker.mjs', import.meta.url));
const sides = [[], []];
for (let run = 0; run < 5; run++) {
  for (let side = 0; side < 2; side++) {
    const factor = mode === 'sensitivity' && side === 1 ? '0.15' : '0';
    const path = mode === 'sensitivity' ? baseline : [baseline, candidate][side];
    const result = spawnSync(process.execPath, [worker, path, factor, condition],
      { encoding: 'utf8' });
    if (result.status !== 0) throw new Error(result.stderr || 'worker failed');
    const sample = JSON.parse(result.stdout.trim());
    sides[side].push(sample);
    if (tsv) appendFileSync(tsv, `${run}\t${side}\t${path}\t${factor}\t${JSON.stringify(sample)}
`);
  }
}
function summary(samples) {
  const rates = samples.map(s => s.rate).sort((a, b) => a - b);
  return { n: rates.length, median: rates[2], min: rates[0], max: rates[4], samples,
    errors: samples.reduce((sum, s) => sum + s.errors, 0) };
}
const [a, b] = sides.map(summary);
console.log(JSON.stringify({ mode, condition, baseline: a, candidate: b,
  delta: b.median - a.median, percent: 100 * (b.median / a.median - 1) }, null, 2));
