import {test} from 'node:test';
import assert from 'node:assert/strict';
import {spawnSync} from 'node:child_process';
const vectors = [
  [['a', 'b'], '610d0a620d0a'],
  [[], ''],
  [['solo'], '736f6c6f0d0a'],
  [['', 'x'], '0d0a780d0a'],
];
for (const [rows, hex] of vectors) {
  test(JSON.stringify(rows), () => {
    const result = spawnSync(process.execPath,
      ['fixture/export.mjs', JSON.stringify({rows})]);
    assert.equal(result.status, 0);
    assert.equal(result.stderr.toString(), '');
    assert.equal(result.stdout.toString('hex'), hex);
  });
}
