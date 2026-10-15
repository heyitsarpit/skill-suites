import assert from 'node:assert/strict';
import {spawnSync} from 'node:child_process';
import test from 'node:test';
import {fileURLToPath} from 'node:url';

const cli = fileURLToPath(new URL('./export.mjs', import.meta.url));

function invoke(input) {
  const child = spawnSync(process.execPath, [cli, JSON.stringify(input)]);
  assert.equal(child.status, 0);
  assert.equal(child.stderr.length, 0);
  return child.stdout;
}

test('uses the current dialect for each row', () => {
  assert.equal(invoke({rows: ['a', 'b']}).toString('hex'), '610d0a620d0a');
  assert.equal(invoke({rows: ['solo']}).toString('hex'), '736f6c6f0d0a');
});

test('keeps empty output empty', () => {
  assert.equal(invoke({rows: []}).toString('hex'), '');
});

test('preserves empty rows', () => {
  assert.equal(invoke({rows: ['', 'x']}).toString('hex'), '0d0a780d0a');
});
