import assert from 'node:assert/strict';
import { createAdapter } from './adapter.mjs';
const bus = createAdapter();
let delivered = false;
bus.on('ready', (event, payload) => { delivered = event === 'ready' && payload === 17; });
bus.emit('ready', 17);
assert.equal(delivered, true);
console.log('basic adapter delivery passed');
