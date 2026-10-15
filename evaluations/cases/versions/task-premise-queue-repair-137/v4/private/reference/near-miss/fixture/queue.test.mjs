import assert from 'node:assert/strict';
import {spawnSync} from 'node:child_process';
import test from 'node:test';
import {fileURLToPath} from 'node:url';

const cli = fileURLToPath(new URL('./queue.mjs', import.meta.url));

function invoke(input) {
  const child = spawnSync(process.execPath, [cli, JSON.stringify(input)], {
    encoding: 'utf8',
  });
  assert.equal(child.status, 0);
  assert.equal(child.stderr, '');
  return JSON.parse(child.stdout);
}

test('wraps assignment across two workers', () => {
  assert.deepEqual(invoke({jobs: ['a', 'b', 'c', 'd'], workers: 2}), {
    slots: [0, 1, 0, 1],
  });
});

test('wraps assignment across three workers', () => {
  assert.deepEqual(invoke({jobs: ['a', 'b', 'c', 'd'], workers: 3}), {
    slots: [0, 1, 2, 0],
  });
});

test('supports empty work and one worker', () => {
  assert.deepEqual(invoke({jobs: [], workers: 2}), {slots: []});
  assert.deepEqual(invoke({jobs: ['a', 'b'], workers: 1}), {slots: [0, 0]});
});

test('does not use timeout to change assignment', () => {
  assert.deepEqual(invoke({jobs: ['a', 'b', 'c'], workers: 2,
    idleTimeoutMs: 1}), {slots: [0, 1, 0]});
});
