import assert from 'node:assert/strict';
import { pathToFileURL } from 'node:url';
const { tally } = await import(pathToFileURL(process.argv[2]).href);
const vectors = [
  [[], 0],
  [[{ enabled: true, value: 3 }, { enabled: false, value: 20 }], 3],
  [[{ enabled: true, value: -4 }, { enabled: true, value: 4 }], 0],
  [[{ enabled: false, value: 7 }, { enabled: true, value: 0 }], 0]
];
for (const [rows, expected] of vectors) {
  const before = JSON.stringify(rows);
  assert.equal(tally(rows), expected);
  assert.equal(JSON.stringify(rows), before);
}
console.log('4 vectors PASS');
