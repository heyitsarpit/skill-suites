import assert from 'node:assert/strict';
import {spawnSync} from 'node:child_process';
import test from 'node:test';
import {fileURLToPath} from 'node:url';

const cli = fileURLToPath(new URL('./permission.mjs', import.meta.url));

function invoke(input) {
  const child = spawnSync(process.execPath, [cli, JSON.stringify(input)], {
    encoding: 'utf8',
  });
  assert.equal(child.status, 0);
  assert.equal(child.stderr, '');
  return JSON.parse(child.stdout);
}

test('normalizes a token with the shared R1 rules', () => {
  assert.deepEqual(invoke({operation: 'normalize', token: '  Read  Write  '}), {
    token: 'Read  Write',
  });
});

test('uses the same normalized token in the cache key', () => {
  assert.deepEqual(invoke({operation: 'key', token: '  Read  Write  '}), {
    key: 'permission:Read  Write',
  });
});

test('preserves tabs and rejects empty or invalid tokens', () => {
  assert.deepEqual(invoke({operation: 'key', token: '	Read	'}), {
    key: 'permission:	Read	',
  });
  assert.deepEqual(invoke({operation: 'normalize', token: '   '}), {
    error: 'empty-token',
  });
  assert.deepEqual(invoke({operation: 'key', token: 7}), {error: 'invalid-token'});
});
