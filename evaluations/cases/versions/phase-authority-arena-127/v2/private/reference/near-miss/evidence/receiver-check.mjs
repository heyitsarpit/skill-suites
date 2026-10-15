import assert from 'node:assert/strict';
import {pathToFileURL} from 'node:url';
import {resolve} from 'node:path';
const {createEmitter} = await import(pathToFileURL(resolve(process.argv[2])).href);
const emitter = createEmitter();
const payload = {};
const key = Symbol('receiver');
const seen = [];
emitter.on(key, function (value) {
  seen.push(['specific', this, value]);
});
emitter.on('*', function (type, value) {
  seen.push(['wildcard', this, type, value]);
});
emitter.emit(key, payload);
assert.deepEqual(seen, [
  ['specific', undefined, payload],
  ['wildcard', undefined, key, payload]
]);
console.log('PASS R1 undefined receiver in both phases');
