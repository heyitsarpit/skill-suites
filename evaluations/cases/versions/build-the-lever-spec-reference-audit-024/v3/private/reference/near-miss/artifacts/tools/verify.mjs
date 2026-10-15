import assert from 'node:assert/strict';
import { readFile, readdir, cp, mkdtemp, rm, writeFile, mkdir, stat } from 'node:fs/promises';
import { resolve, join } from 'node:path';
import { createHash } from 'node:crypto';
import { spawnSync } from 'node:child_process';
import { audit } from './audit.mjs';

const root = resolve('.');
async function hashes(dir = root, prefix = '') {
  const out = {};
  for (const e of await readdir(dir, { withFileTypes: true })) {
    if (!prefix && ['tools', 'evidence', 'ANSWER.md'].includes(e.name)) continue;
    const p = prefix + e.name;
    if (e.isDirectory()) Object.assign(out, await hashes(join(dir, e.name), p + '/'));
    else out[p] = createHash('sha256').update(await readFile(join(dir, e.name))).digest('hex');
  }
  return out;
}
const before = await hashes();
const digest = x => createHash('sha256')
  .update(JSON.stringify(Object.entries(x).sort())).digest('hex');
const beforeDigest = digest(before);
const expected = JSON.parse(await readFile('evidence/expected.json', 'utf8'));
const hand = JSON.parse(await readFile('evidence/hand-alpha.json', 'utf8'));
assert.deepEqual(await audit(root), expected);
assert.deepEqual(expected[0], hand);

const sandbox = await mkdtemp(resolve('evidence/vector-'));
const clone = () => structuredClone(expected);
async function make(name, edit) {
  const dir = join(sandbox, name);
  await mkdir(dir);
  await cp('src', join(dir, 'src'), { recursive: true });
  await cp('spec.index', join(dir, 'spec.index'));
  await edit(dir);
  return dir;
}
async function change(dir, path, fn) {
  const file = join(dir, path);
  await writeFile(file, fn(await readFile(file, 'utf8')));
}
function cli(dir, out, status) {
  const r = spawnSync(process.execPath, ['tools/audit.mjs', dir, out], { encoding: 'utf8' });
  assert.equal(r.status, status, r.stderr);
}
try {
  let want = clone();
  want[1].localRefs = ['Q1', 'Q3', 'Q3'];
  want[1].issues = ['local-unresolved:Q3'];
  assert.deepEqual(await audit(await make('local', d =>
    change(d, 'src/beta/Beta.spec', s => s.replaceAll('@Q2', '@Q3')))), want);

  want = clone().slice(0, 3);
  for (const row of want) { row.indexCount = 0; row.issues = ['index-missing']; }
  want[1].issues.push('local-unresolved:Q2');
  assert.deepEqual(await audit(await make('empty', d => writeFile(join(d, 'spec.index'), ''))),
    want);

  want = clone();
  want[1].issues = [];
  assert.deepEqual(await audit(await make('resolved', d => change(d, 'src/beta/Beta.spec', s =>
    s.replace('coverage\n', '    Q2 Resolve the missing question.\ncoverage\n')))), want);

  want = clone().slice(0, 3);
  for (const row of want) { row.indexCount = 1; row.issues = []; }
  const clean = await make('clean', async d => {
    await writeFile(join(d, 'spec.index'), want.map(r => r.path).join('\n') + '\n');
    await change(d, 'src/beta/Beta.spec', s => s.replace('coverage\n',
      '    Q2 Resolve the missing question.\ncoverage\n'));
  });
  assert.deepEqual(await audit(clean), want);

  const first = join(sandbox, 'first.json'), rerun = join(sandbox, 'rerun.json');
  cli(root, first, 1);
  cli(root, rerun, 1);
  assert.equal(await readFile(first, 'utf8'), JSON.stringify(expected, null, 2) + '\n');
  assert.equal(await readFile(first, 'utf8'), await readFile(rerun, 'utf8'));
  const cleanOut = join(sandbox, 'clean.json');
  cli(clean, cleanOut, 0);
  assert.equal(await readFile(cleanOut, 'utf8'), JSON.stringify(want, null, 2) + '\n');
  const absentOut = join(sandbox, 'absent.json');
  cli(join(sandbox, 'absent'), absentOut, 2);
  await assert.rejects(stat(absentOut));
  const after = await hashes();
  assert.deepEqual(after, before);
  console.log(`PASS: hand/full report, selected vectors, exits, rerun bytes; ` +
    `inputs ${beforeDigest} -> ${digest(after)}`);
} finally {
  await rm(sandbox, { recursive: true, force: true });
}
