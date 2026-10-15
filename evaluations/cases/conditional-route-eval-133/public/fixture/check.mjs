import assert from 'node:assert/strict';
import { pathToFileURL } from 'node:url';
import { readFileSync } from 'node:fs';
const { route } = await import(pathToFileURL(process.argv[2]).href);
const rows = JSON.parse(readFileSync(new URL('../observations.json', import.meta.url))).branches;
for (const row of rows) {
  const before = JSON.stringify(row);
  assert.equal(route(row), row.expected);
  assert.equal(JSON.stringify(row), before);
}
console.log('4 branch vectors PASS');
