import assert from 'node:assert/strict';
import { pathToFileURL } from 'node:url';
const { reduce } = await import(pathToFileURL(process.argv[2]).href);
const vectors = [
  [[{key:'b',value:2},{key:'a',value:1},{key:'b',value:9}],
   [{key:'a',value:1},{key:'b',value:2}]],
  [[{key:'',value:-0},{key:'Z',value:3},{key:'a',value:4},
    {key:'x',value:Infinity},{key:'Z',value:8}],
   [{key:'',value:-0},{key:'Z',value:3},{key:'a',value:4}]],
  [[], []]
];
for (const [input, expected] of vectors) {
  const before = structuredClone(input);
  assert.deepEqual(reduce(input), expected);
  assert.deepEqual(input, before);
}
console.log('PASS: Dock collisions; Pier edge keys; empty input; preservation');
