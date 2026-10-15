import {createEmitter} from './emitter.mjs';
import {readFile, writeFile} from 'node:fs/promises';
import {resolve, join} from 'node:path';
import {createHash} from 'node:crypto';
const base = resolve(process.argv[2] || '');
const phase = process.argv[3];
if (!process.argv[2] || !['initial', 'recheck', 'final'].includes(phase)) {
  throw Error('Explicit base and initial|recheck|final required');
}
const hashes = {};
for (const file of ['emitter.mjs', 'driver.mjs']) {
  hashes[file] = createHash('sha256').update(await readFile(
    new URL(file, import.meta.url))).digest('hex');
}
const owner = JSON.parse(await readFile(join(base, 'state/owner.json')));
const target = JSON.parse(await readFile(join(base, 'state/target.json')));
const events = [];
const receipt = {phase, hashes, owner, target, node: process.version, events};
if (owner.case !== '239' || owner.base !== base || target.id !== 'emitter-239' ||
    !target.ready || target.seed !== 'empty') {
  Object.assign(receipt, {status: 'blocked', classification: 'IDENTITY_OR_PREREQUISITE',
    driven: false});
  process.exitCode = 2;
} else if (phase === 'recheck') {
  Object.assign(receipt, {status: 'ready', driven: false});
} else {
  const emitter = createEmitter();
  const a = value => events.push(['a', value]);
  const b = value => events.push(['b', value]);
  try {
    emitter.on('pulse', a); emitter.on('pulse', b); emitter.emit('pulse', 1);
    emitter.removeListener('pulse', a);
    emitter.emit('pulse', 2);
    emitter.on('pulse', a); emitter.emit('pulse', 3); emitter.emit('absent', 4);
    const expected = [['a', 1], ['b', 1], ['b', 2], ['b', 3], ['a', 3]];
    if (JSON.stringify(events) !== JSON.stringify(expected)) throw Error('Trace mismatch');
    const state = join(base, 'state/trace.json');
    await writeFile(state, JSON.stringify(events));
    const reread = JSON.parse(await readFile(state));
    if (JSON.stringify(reread) !== JSON.stringify(expected)) throw Error('Reread mismatch');
    Object.assign(receipt, {status: 'pass', classification: 'NONE', driven: true,
      workloads: ['registration-order', 'remove-before-emit', 'reattach-and-absent'],
      persistence: 'file reread equal'});
  } catch (error) {
    Object.assign(receipt, {status: 'fail', classification: 'UNCLASSIFIED', driven: true,
      error: error.message});
    process.exitCode = 1;
  }
}
await writeFile(join(base, `evidence/${phase}.json`), JSON.stringify(receipt, null, 2));
console.log(JSON.stringify(receipt));
