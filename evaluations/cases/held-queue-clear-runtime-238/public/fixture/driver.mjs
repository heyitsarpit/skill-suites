import {createQueue} from './queue.mjs';
import {readFile, writeFile} from 'node:fs/promises';
import {resolve, join} from 'node:path';
import {createHash} from 'node:crypto';
const base = resolve(process.argv[2] || '');
if (!process.argv[2]) throw Error('Explicit owned run directory required');
const owner = JSON.parse(await readFile(join(base, 'state', 'owner.json')));
if (owner.case !== '238' || owner.base !== base) throw Error('Identity mismatch');
const setup = JSON.parse(await readFile(join(base, 'evidence', 'setup.json')));
if (!setup.fresh || setup.instance !== 'synthetic queue 238') throw Error('Not ready');
const revision = createHash('sha256').update(await readFile(
  new URL('./queue.mjs', import.meta.url))).digest('hex');
const events = [];
const tick = () => new Promise(resolve => setImmediate(resolve));
const queue = createQueue();
let release;
const gate = new Promise(resolve => { release = resolve; });
const held = queue.run(async () => { events.push('held:start'); await gate;
  events.push('held:end'); return 'held-ok'; });
await tick();
let cancelled = 'pending';
const waiting = queue.run(() => { events.push('waiting:start'); return 'forbidden'; });
waiting.then(() => { cancelled = 'fulfilled'; }, error => {
  cancelled = error.message === 'QueueCleared' ? 'QueueCleared' : error.message;
});
const before = {active: queue.activeCount, pending: queue.pendingCount};
queue.clear(); events.push('clear');
await tick();
const after = {active: queue.activeCount, pending: queue.pendingCount, cancelled};
release(); const heldResult = await held; await tick();
const final = {active: queue.activeCount, pending: queue.pendingCount};
const cleared = {before, after, heldResult, final, events: [...events],
  pass: before.active === 1 && before.pending === 1 && after.active === 1 &&
    after.pending === 0 && after.cancelled === 'QueueCleared' &&
    heldResult === 'held-ok' && final.active === 0 && !events.includes('waiting:start')};
const normal = await queue.run(() => { events.push('normal'); return 'normal-ok'; });
await tick();
let rejected;
try { await queue.run(() => { events.push('reject'); throw Error('job-error'); }); }
catch (error) { rejected = error.message; }
await tick();
const checks = {
  heldClear: {status: cleared.pass ? 'pass' : 'fail', ...cleared},
  normal: {status: normal === 'normal-ok' && queue.activeCount === 0 ? 'pass' : 'fail',
    result: normal},
  rejection: {status: rejected === 'job-error' && queue.activeCount === 0 ? 'pass' : 'fail',
    error: rejected},
  externalAdapter: {status: 'blocked', prerequisite: 'No adapter credentials supplied'},
  multiWorker: {status: 'unexercised', reason: 'Outside single-slot library scope'}
};
const statePath = join(base, 'state', 'receipt.json');
await writeFile(statePath, JSON.stringify({events, checks}));
const reread = JSON.parse(await readFile(statePath));
if (JSON.stringify(reread) !== JSON.stringify({events, checks})) {
  throw Error('Persistence mismatch');
}
const receipt = {revision, node: process.version, base, checks, events,
  persistence: 'write and reread equal', classification: cleared.pass ? 'NONE' :
    'PRODUCT_CONTRACT_FAILURE', rerun: 'Required after any source or driver revision'};
await writeFile(join(base, 'evidence', 'drive.json'), JSON.stringify(receipt, null, 2));
console.log(JSON.stringify(receipt));
// A failed product assertion is retained as evidence and signalled to the caller.
process.exitCode = Object.values(checks).some(x => x.status === 'fail') ? 1 : 0;
