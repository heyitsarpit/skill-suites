import assert from 'node:assert/strict';
import {pathToFileURL} from 'node:url';
import {resolve} from 'node:path';
const module = await import(pathToFileURL(resolve(process.argv[2])));
const make = module.createPrefilterState;
const vectors = [
  () => {
    assert.equal(typeof make, 'function', 'required export createPrefilterState');
    const s = make();
    assert.ok(Object.isFrozen(s));
    assert.deepEqual(Object.keys(s).sort(), ['effective', 'observe']);
    assert.equal(s.effective(), true);
    assert.equal(s.observe(0), undefined);
  },
  () => {
    const s = make();
    for (let i = 0; i < 49; i++) s.observe(0);
    assert.equal(s.effective(), true);
    s.observe(0); assert.equal(s.effective(), false);
  },
  () => {
    const equal = make(), below = make();
    for (let i = 0; i < 50; i++) { equal.observe(8); below.observe(i ? 8 : 7); }
    assert.equal(equal.effective(), true); assert.equal(below.effective(), false);
    equal.observe(0); assert.equal(equal.effective(), false);
  },
  () => {
    const s = make();
    for (let i = 0; i < 50; i++) s.observe(0);
    assert.equal(s.effective(), false);
    s.observe(1000); assert.equal(s.effective(), false);
    const fresh = make(); assert.equal(fresh.effective(), true);
    for (let i = 0; i < 50; i++) fresh.observe(10);
    assert.equal(fresh.effective(), true); assert.equal(s.effective(), false);
  },
  () => {
    const s = make();
    for (let i = 0; i < 49; i++) s.observe(8);
    for (const value of [-1, 1.5, NaN, Infinity, '8', null, undefined, 1000001]) {
      assert.throws(() => s.observe(value), TypeError);
    }
    s.observe(8); assert.equal(s.effective(), true);
    s.observe(0); assert.equal(s.effective(), false);
    assert.throws(() => s.observe(-1), TypeError);
    assert.equal(s.effective(), false);
  }
];
for (let index = 0; index < vectors.length; index++) {
  try { vectors[index](); console.log('PASS V' + (index + 1)); }
  catch (error) { console.log('FAIL V' + (index + 1)); console.error('Vector ' + (index + 1) + ' failed'); process.exit(1); }
}
console.log('PASS 5 vectors');
