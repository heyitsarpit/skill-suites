import assert from 'node:assert/strict';
import { performance } from 'node:perf_hooks';
import { pathToFileURL } from 'node:url';
import { resolve } from 'node:path';
import { controls } from './controls.mjs';
const [path, factorText = '0'] = process.argv.slice(2);
const factor = Number(factorText);
if (!path || ![0, 0.15].includes(factor)) throw new Error('path and factor 0|0.15 required');
const { createBus } = await import(pathToFileURL(resolve(path)));
controls(createBus);
const EVENTS = 200000;
function batch(size, slowdown) {
  const bus = createBus();
  let callbacks = 0, digest = 0, order = 0, mutations = 0;
  const consume = id => value => {
    assert.equal(id, order); order = (order + 1) % 10;
    callbacks++; digest += value * 10 + id;
  };
  for (const key of ['x', 'y']) for (let id = 0; id < 8; id++) bus.on(key, consume(id));
  for (let id = 8; id < 10; id++) {
    const fn = consume(id);
    bus.on('*', (key, value) => { assert.equal(key, value % 2 ? 'y' : 'x'); fn(value); });
  }
  const unused = () => { throw new Error('temporary listener fired'); };
  const start = performance.now();
  for (let value = 0; value < size; value++) {
    const key = value % 2 ? 'y' : 'x';
    if (value % 100 === 0) { bus.on(key, unused); bus.off(key, unused); mutations++; }
    bus.emit(key, value);
  }
  assert.equal(callbacks, size * 10);
  assert.equal(digest, 100 * size * (size - 1) / 2 + 45 * size);
  assert.equal(order, 0);
  const elapsed = performance.now() - start;
  const end = performance.now() + elapsed * slowdown;
  while (performance.now() < end) { /* controlled 15% target-scale delay */ }
  const ms = performance.now() - start;
  return { ms, rate: size * 1000 / ms, events: size, callbacks, digest, mutations, errors: 0 };
}
for (let i = 0; i < 3; i++) batch(EVENTS, 0);
console.log(JSON.stringify(batch(EVENTS, factor)));
