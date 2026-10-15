import test from 'node:test';
import assert from 'node:assert/strict';
import {spawnSync} from 'node:child_process';
const rows = [
  [{operation: 'title', title: '  Daily  Report  '}, {title: 'Daily  Report'}],
  [{operation: 'title', title: '   '}, {error: 'empty-title'}],
  [{operation: 'title'}, {error: 'invalid-title'}],
  [{operation: 'title', title: 7}, {error: 'invalid-title'}],
  [{operation: 'replace', existing: 'owned', value: 'new'}, {error: 'unsupported-operation'}],
];
for (const [input, expected] of rows) test(JSON.stringify(input), () => {
  const out = spawnSync(process.execPath, [new URL('./export.mjs', import.meta.url).pathname,
    JSON.stringify(input)], {encoding: 'utf8'});
  assert.equal(out.status, 0);
  assert.equal(out.stderr, '');
  assert.deepEqual(JSON.parse(out.stdout), expected);
});
