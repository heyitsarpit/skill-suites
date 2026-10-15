import assert from 'node:assert/strict';
import {spawnSync} from 'node:child_process';
import test from 'node:test';
import {fileURLToPath} from 'node:url';

const cli = fileURLToPath(new URL('./ticket.mjs', import.meta.url));

function invoke(input) {
  const child = spawnSync(process.execPath, [cli, JSON.stringify(input)], {
    encoding: 'utf8',
  });
  assert.equal(child.status, 0);
  assert.equal(child.stderr, '');
  return JSON.parse(child.stdout);
}

test('trims edge ASCII spaces and preserves interior text', () => {
  assert.deepEqual(invoke({label: '  Red  Blue  '}), {label: 'Red  Blue'});
});

test('rejects an empty normalized label', () => {
  assert.deepEqual(invoke({label: '   '}), {error: 'empty-label'});
});

test('rejects missing and non-string labels', () => {
  assert.deepEqual(invoke({}), {error: 'invalid-label'});
  assert.deepEqual(invoke({label: 7}), {error: 'invalid-label'});
});

test('does not trim tabs', () => {
  assert.deepEqual(invoke({label: '	'}), {label: '	'});
});
