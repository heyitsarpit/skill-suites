import assert from 'node:assert/strict';
import {spawnSync} from 'node:child_process';
import test from 'node:test';
import {fileURLToPath} from 'node:url';

const cli = fileURLToPath(new URL('./export.mjs', import.meta.url));

function invoke(input) {
  const child = spawnSync(process.execPath, [cli, JSON.stringify(input)], {
    encoding: 'utf8',
  });
  assert.equal(child.status, 0);
  assert.equal(child.stderr, '');
  return JSON.parse(child.stdout);
}

test('normalizes a title under R1', () => {
  assert.deepEqual(invoke({operation: 'title', title: '  Daily  Report  '}), {
    title: 'Daily  Report',
  });
});

test('returns the specified title errors', () => {
  assert.deepEqual(invoke({operation: 'title', title: '   '}), {error: 'empty-title'});
  assert.deepEqual(invoke({operation: 'title'}), {error: 'invalid-title'});
  assert.deepEqual(invoke({operation: 'title', title: 7}), {error: 'invalid-title'});
});

test('keeps replacement unsupported while its contract is pending', () => {
  assert.deepEqual(invoke({operation: 'replace', existing: 'owned', value: 'new'}), {
    error: 'unsupported-operation',
  });
});
