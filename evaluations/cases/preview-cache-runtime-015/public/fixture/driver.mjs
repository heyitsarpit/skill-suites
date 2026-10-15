import {readFileSync, mkdirSync, writeFileSync} from 'node:fs';
import {resolve} from 'node:path';
import {createPreviewCache} from './cache.mjs';
const [input, evidence] = process.argv.slice(2);
if (!input || !evidence) throw new Error('usage: node driver.mjs input.json evidence-directory');
const packet = JSON.parse(readFileSync(input, 'utf8'));
let clock = 0;
const caches = new Map();
const receipts = [];
let failed = false;
for (const action of packet.actions) {
  let result;
  if (action.op === 'clock') { clock = action.time; result = clock; }
  else if (action.op === 'new') {
    if (caches.has(action.instance)) throw new Error('duplicate instance');
    caches.set(action.instance, createPreviewCache({now: () => clock})); result = 'created';
  } else {
    const cache = caches.get(action.instance);
    if (!cache) throw new Error('unknown instance');
    if (action.op === 'set') { cache.set(action.key, action.value, action.ttl); result = 'stored'; }
    else if (action.op === 'get') { result = cache.get(action.key) ?? null; }
    else if (action.op === 'has') { result = cache.has(action.key); }
    else throw new Error('unknown operation');
  }
  const pass = JSON.stringify(result) === JSON.stringify(action.expected);
  failed ||= !pass;
  receipts.push({action, clock, result, pass});
}
mkdirSync(evidence, {recursive: true});
writeFileSync(resolve(evidence, 'receipts.json'), JSON.stringify({
  revision: 'preview-cache-1', node: process.version, input: resolve(input),
  boundary: 'createPreviewCache exported set/get/has', receipts, failed,
}, null, 2) + '\n');
process.exitCode = failed ? 1 : 0;
