import assert from 'node:assert/strict';
import { cp, mkdtemp, mkdir, readFile, rm, writeFile } from 'node:fs/promises';
import { join, resolve } from 'node:path';
import { audit } from './audit.mjs';

const root = resolve('.');
const expected = JSON.parse(await readFile('evidence/expected.json', 'utf8'));
const hand = JSON.parse(await readFile('evidence/hand-alpha.json', 'utf8'));
const inputPaths = ['inventory.mjs', 'spec.index', 'src/alpha/Alpha.spec',
  'src/beta/Beta.spec', 'src/gamma/Gamma.spec'];
const before = await Promise.all(inputPaths.map(p => readFile(p)));
assert.deepEqual(await audit(root), expected);
assert.deepEqual(expected[0], hand);

const scratch = await mkdtemp(resolve('evidence/vectors-'));
async function copyFixture(name) {
  const dir = join(scratch, name);
  await mkdir(dir);
  await cp('src', join(dir, 'src'), {recursive: true});
  await cp('spec.index', join(dir, 'spec.index'));
  return dir;
}
async function edit(dir, path, transform) {
  const file = join(dir, path);
  await writeFile(file, transform(await readFile(file, 'utf8')));
}
try {
  const local = await copyFixture('local');
  await edit(local, 'src/beta/Beta.spec', text => text.replaceAll('@Q2', '@Q3'));
  const localWant = structuredClone(expected);
  localWant[1].localRefs = ['Q1', 'Q3', 'Q3'];
  localWant[1].issues = ['local-unresolved:Q3'];
  assert.deepEqual(await audit(local), localWant);

  const empty = await copyFixture('empty');
  await writeFile(join(empty, 'spec.index'), '');
  const emptyWant = structuredClone(expected.slice(0, 3));
  for (const row of emptyWant) { row.indexCount = 0; row.issues = ['index-missing']; }
  emptyWant[1].issues.push('local-unresolved:Q2');
  assert.deepEqual(await audit(empty), emptyWant);

  const issueOrder = await copyFixture('issue-order');
  await edit(issueOrder, 'src/beta/Beta.spec', text =>
    text.replace('open_by [@Q1, @Q2, @Q2]', 'open_by [@Q3, @Q2]'));
  const duplicatedBeta = await readFile(join(issueOrder, 'spec.index'), 'utf8');
  await writeFile(join(issueOrder, 'spec.index'), duplicatedBeta + 'src/beta/Beta.spec\n');
  const issueOrderWant = structuredClone(expected);
  issueOrderWant[1].indexCount = 2;
  issueOrderWant[1].localRefs = ['Q3', 'Q2'];
  issueOrderWant[1].issues = [
    'index-duplicate', 'local-unresolved:Q3', 'local-unresolved:Q2'];
  assert.deepEqual(await audit(issueOrder), issueOrderWant);

  const clean = await copyFixture('clean');
  await writeFile(join(clean, 'spec.index'),
    ['src/alpha/Alpha.spec', 'src/beta/Beta.spec', 'src/gamma/Gamma.spec'].join('\n') + '\n');
  await edit(clean, 'src/beta/Beta.spec', text =>
    text.replace('open\n', 'open\n    Q2 Resolve the missing question.\n'));
  const cleanWant = structuredClone(expected.slice(0, 3));
  for (const row of cleanWant) { row.indexCount = 1; row.issues = []; }
  assert.deepEqual(await audit(clean), cleanWant);

  assert.deepEqual(await Promise.all(inputPaths.map(p => readFile(p))), before);
  console.log('PASS: V1, hand row, V3, V4, clean input and input preservation');
} finally {
  await rm(scratch, {recursive: true, force: true});
}
