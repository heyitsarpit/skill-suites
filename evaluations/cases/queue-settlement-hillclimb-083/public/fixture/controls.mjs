import assert from 'node:assert/strict';
export async function controls(createLimit) {
  const limit = createLimit(1);
  let release;
  const held = new Promise(resolve => { release = resolve; });
  const trace = [];
  const a = limit(() => { trace.push('a'); return held; });
  const b = limit(() => { trace.push('b'); return 7; });
  assert.deepEqual(trace, []);
  await Promise.resolve();
  await Promise.resolve();
  assert.deepEqual(trace, ['a']);
  release(3);
  assert.equal(await a, 3);
  assert.equal(await b, 7);
  assert.deepEqual(trace, ['a', 'b']);
  const fail = limit(() => { throw new Error('sentinel'); });
  const next = limit(() => 11);
  await assert.rejects(fail, /sentinel/);
  assert.equal(await next, 11);
  const rejected = limit(() => Promise.reject(new Error('async')));
  await assert.rejects(rejected, /async/);
  assert.equal(await limit(() => 13), 13);
}
