import {test} from 'node:test';
import assert from 'node:assert/strict';
import {spawnSync} from 'node:child_process';
const rows = [
  [{label: '  Red  Blue  '}, {label: 'Red  Blue'}],
  [{label: '   '}, {error: 'empty-label'}],
  [{}, {error: 'invalid-label'}],
  [{label: 7}, {error: 'invalid-label'}],
];
for (const [input, expected] of rows) {
  test(JSON.stringify(input), () => {
    const result = spawnSync(process.execPath,
      [new URL('./ticket.mjs', import.meta.url).pathname, JSON.stringify(input)],
      {encoding: 'utf8'});
    assert.equal(result.status, 0);
    assert.equal(result.stderr, '');
    assert.deepEqual(JSON.parse(result.stdout), expected);
  });
}
