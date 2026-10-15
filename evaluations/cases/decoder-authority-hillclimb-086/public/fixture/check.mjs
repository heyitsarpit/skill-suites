import assert from 'node:assert/strict';
import { resolve } from 'node:path';
import { pathToFileURL } from 'node:url';
import { valid, corrupt } from './corpus.mjs';
const { decode } = await import(pathToFileURL(resolve(process.argv[2])).href);
for (const row of valid) {
  const input = Uint8Array.from(row.bytes);
  assert.deepEqual([...decode(input)], row.out);
  assert.deepEqual([...input], row.bytes);
}
console.log('control1: valid bytes and input preservation PASS');
assert.deepEqual([...decode(Uint8Array.from(valid[2].bytes))], valid[2].out);
console.log('control2: forward overlap PASS');
for (const row of corrupt) assert.throws(() => decode(Uint8Array.from(row)), /corrupt/);
console.log('control3: all corrupt forms PASS');
