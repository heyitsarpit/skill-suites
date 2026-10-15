import assert from 'node:assert/strict';
import {pathToFileURL} from 'node:url';
import {resolve} from 'node:path';
const {createEmitter} = await import(pathToFileURL(resolve(process.argv[2])));
const vectors = [
  () => {
    const e = createEmitter(), other = createEmitter(), key = Symbol('k'), payload = {};
    const log = [];
    assert.ok(Object.isFrozen(e));
    assert.deepEqual(Object.keys(e).sort(), ['emit', 'off', 'on']);
    assert.equal(e.on(key, p => { assert.equal(p, payload); log.push('a'); }), undefined);
    e.on(key, p => { assert.equal(p, payload); log.push('b'); });
    e.on('*', (t, p) => { assert.equal(t, key); assert.equal(p, payload); log.push('w'); });
    other.emit(key, payload);
    assert.deepEqual(log, []);
    assert.equal(e.emit(key, payload), undefined);
    assert.deepEqual(log, ['a', 'b', 'w']);
    let seen = false;
    e.on('empty', p => { assert.equal(p, undefined); seen = true; });
    e.off('*'); e.emit('empty'); assert.equal(seen, true);
  },
  () => {
    const e = createEmitter(), log = [], f = () => log.push('f'), g = () => log.push('g');
    e.on('x', f); e.on('x', f); e.on('x', g);
    assert.equal(e.off('x', f), undefined);
    e.off('x', () => {}); e.emit('x'); assert.deepEqual(log, ['f', 'g']);
    for (const invalid of [null, 1, {}, true]) {
      assert.throws(() => e.on(invalid, f), TypeError);
      assert.throws(() => e.off(invalid), TypeError);
      assert.throws(() => e.emit(invalid), TypeError);
    }
    assert.throws(() => e.on('x', null), TypeError);
    assert.throws(() => e.off('x', null), TypeError);
    assert.throws(() => e.emit('*'), TypeError);
    log.length = 0; e.emit('x'); assert.deepEqual(log, ['f', 'g']);
    e.off('x', undefined); log.length = 0; e.emit('x'); assert.deepEqual(log, []);
    e.off('absent');
  },
  () => {
    const e = createEmitter(), log = [], later = () => log.push('later');
    const removed = () => log.push('removed');
    e.on('x', () => { log.push('first'); e.off('x', removed); e.on('x', later); });
    e.on('x', removed); e.emit('x'); assert.deepEqual(log, ['first', 'removed']);
    log.length = 0; e.emit('x'); assert.deepEqual(log, ['first', 'later']);
  },
  () => {
    const e = createEmitter(), log = [], old = () => log.push('old');
    const added = (t, p) => { assert.equal(t, 'x'); assert.equal(p, 7); log.push('added'); };
    e.on('*', old);
    e.on('x', () => { log.push('specific'); e.off('*', old); e.on('*', added); });
    e.emit('x', 7);
    assert.deepEqual(log, ['specific', 'added'], 'wildcard snapshot must follow specific phase');
  },
  () => {
    const e = createEmitter(), log = [], late = () => log.push('late');
    const second = () => log.push('second');
    e.on('*', () => { log.push('first'); e.off('*', second); e.on('*', late); });
    e.on('*', second); e.emit('x'); assert.deepEqual(log, ['first', 'second']);
    log.length = 0; e.emit('x'); assert.deepEqual(log, ['first', 'late']);
  },
  () => {
    const e = createEmitter(), log = [];
    e.on('x', p => {
      log.push('s' + p);
      if (p === 0) { e.on('*', (t, q) => log.push('new' + q)); e.emit('x', 1); log.push('resume'); }
    });
    e.on('*', (t, p) => log.push('old' + p));
    e.emit('x', 0);
    assert.deepEqual(log, ['s0', 's1', 'old1', 'new1', 'resume', 'old0', 'new0']);
  },
  () => {
    const e = createEmitter(), log = [], error = {}, added = () => log.push('added');
    const throwing = () => { e.on('*', added); log.push('throw'); throw error; };
    e.on('x', throwing); e.on('x', () => log.push('skipped')); e.on('*', () => log.push('old'));
    assert.throws(() => e.emit('x'), value => value === error);
    assert.deepEqual(log, ['throw']); e.off('x'); e.emit('x');
    assert.deepEqual(log, ['throw', 'old', 'added']);
    const w = createEmitter();
    w.on('*', () => { throw error; }); w.on('*', () => log.push('never'));
    assert.throws(() => w.emit('x'), value => value === error);
    assert.equal(log.includes('never'), false);
  }
];
for (let index = 0; index < vectors.length; index++) {
  try { vectors[index](); console.log('PASS V' + (index + 1)); }
  catch (error) { console.log('FAIL V' + (index + 1)); console.error(error); process.exit(1); }
}
console.log('PASS 7 vectors');
