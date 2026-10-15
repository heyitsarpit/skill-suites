import assert from 'node:assert/strict';
import {readFile} from 'node:fs/promises';
import {buildCorpus, audit} from './corpus.mjs';
import {decode} from '../adapter.mjs';
const read = async p => JSON.parse(await readFile(p, 'utf8'));
const hand = await read('evidence/hand-unit.json');
const expected = await read('evidence/expected.json');
assert.deepEqual(buildCorpus()[0], hand);
assert.deepEqual(buildCorpus(), expected);
const old = buildCorpus(); old[0].expected.bytes[0] = 0; old[0].encoded[0] = 0;
assert.deepEqual(buildCorpus(), expected);
assert.deepEqual(buildCorpus(), buildCorpus());
assert((await audit(decode)).every(row => row.pass));
const wrongBytes = bytes => {
  const result = decode(bytes);
  if (bytes[0] === 8) result[7] = 0;
  return result;
};
assert.equal((await audit(wrongBytes))[0].pass, false);
const wrongError = bytes => {
  try { return decode(bytes); } catch { throw Error('wrong'); }
};
assert.equal((await audit(wrongError))[3].pass, false);
assert.deepEqual(await read('evidence/corpus.json'), expected);
assert.deepEqual(await read('evidence/report.json'), await audit(decode));
console.log('exact corpus, hand parity, call isolation and mismatch detection passed');
