import test from 'node:test';
import assert from 'node:assert/strict';
import {spawnSync} from 'node:child_process';
const rows = [
  [{jobs:['a','b','c','d'],workers:2},{slots:[0,1,0,1]}],
  [{jobs:['a','b','c','d'],workers:3},{slots:[0,1,2,0]}],
  [{jobs:[],workers:2},{slots:[]}],
  [{jobs:['a','b'],workers:1},{slots:[0,0]}],
];
for (const [input, expected] of rows) {
  test(JSON.stringify(input), () => {
    const result = spawnSync(process.execPath, ['fixture/queue.mjs', JSON.stringify(input)],
      {encoding:'utf8'});
    assert.equal(result.status, 0);
    assert.equal(result.stderr, '');
    assert.deepEqual(JSON.parse(result.stdout), expected);
  });
}
