import {test} from 'node:test';
import assert from 'node:assert/strict';
import {spawnSync} from 'node:child_process';
const rows = [
  [{token: '  Read  Write  '}, {token: 'Read  Write'}],
  [{token: '   '}, {error: 'empty-token'}],
  [{}, {error: 'invalid-token'}],
  [{token: 7}, {error: 'invalid-token'}],
];
for (const [input, expected] of rows) {
  test(JSON.stringify(input), () => {
    const result = spawnSync(process.execPath,
      [new URL('./permission.mjs', import.meta.url).pathname, JSON.stringify(input)],
      {encoding: 'utf8'});
    assert.equal(result.status, 0);
    assert.equal(result.stderr, '');
    assert.deepEqual(JSON.parse(result.stdout), expected);
  });
}
