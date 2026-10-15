import assert from 'node:assert/strict';
import {pathToFileURL} from 'node:url';
const {encode} = await import(pathToFileURL(process.argv[2]));
const text = (...bytes) => String.fromCharCode(...bytes);
const vectors = [
  [[], ''],
  [['a', 'b'], text(97, 9, 98)],
  [[text(120, 9, 121), 'z'], text(120, 92, 116, 121, 9, 122)],
  [[text(97, 92, 98), ''], text(97, 92, 92, 98, 9)],
];
for (const [input, expected] of vectors) {
  const before = [...input];
  assert.equal(encode(input), expected);
  assert.deepEqual(input, before);
}
console.log('PASS 4 vectors; input preserved');
