import assert from 'node:assert/strict';
import { pathToFileURL } from 'node:url';
const { normalize } = await import(pathToFileURL(process.argv[2]).href);
const vectors = [
  { id: 'Cedar', input: [{key:'z',value:1},{key:'a',value:2}],
    output: [{key:'a',value:2},{key:'z',value:1}] },
  { id: 'Maple', input: [{key:'a',value:1},{key:'a',value:3},{key:5,value:4},
      {key:'b',value:NaN},{key:'c',value:Infinity}], output: [{key:'a',value:3}] },
  { id: 'Birch', input: [{key:'',value:-0},{key:'A',value:-2},{key:'a',value:0}],
    output: [{key:'',value:-0},{key:'A',value:-2},{key:'a',value:0}] }
];
for (const v of vectors) {
  const before = structuredClone(v.input);
  assert.deepEqual(normalize(v.input), v.output, v.id);
  assert.deepEqual(v.input, before, `${v.id}: input mutation`);
}
console.log('PASS: Cedar Maple Birch; exact output and input preservation');
