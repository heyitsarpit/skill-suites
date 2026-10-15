import { readFileSync, writeFileSync, renameSync, mkdirSync, unlinkSync, realpathSync } from 'node:fs';
import { resolve, relative, dirname, sep } from 'node:path';
import { fileURLToPath } from 'node:url';
import { createAdapter } from '../adapter.mjs';
const name = value => typeof value === 'string' && /^[A-Za-z0-9-]{1,32}$/.test(value);
const event = value => value === '*' || name(value);
function demand(ok, reason) { if (!ok) throw new Error(reason); }
function keys(value, expected) {
  demand(value && typeof value === 'object' && !Array.isArray(value), 'object required');
  demand(Object.keys(value).sort().join(',') === [...expected].sort().join(','), 'fields');
}
export function validate(s) {
  keys(s, ['id', 'handlers', 'registrations', 'steps']);
  demand(name(s.id), 'scenario id');
  demand(Array.isArray(s.handlers) && s.handlers.length <= 16, 'handlers');
  const ids = new Set();
  for (const h of s.handlers) {
    keys(h, ['id', 'actions']);
    demand(name(h.id) && !ids.has(h.id), 'handler id');
    ids.add(h.id);
    demand(Array.isArray(h.actions) && h.actions.length <= 8, 'actions');
  }
  const target = (item, action) => {
    keys(item, action ? ['op', 'event', 'handler'] : ['event', 'handler']);
    demand(event(item.event) && ids.has(item.handler), 'target');
    if (action) demand(['on', 'off'].includes(item.op), 'action op');
  };
  for (const h of s.handlers) for (const action of h.actions) target(action, true);
  demand(Array.isArray(s.registrations) && s.registrations.length <= 32, 'registrations');
  for (const r of s.registrations) target(r, false);
  demand(Array.isArray(s.steps) && s.steps.length >= 1 && s.steps.length <= 16, 'steps');
  for (const step of s.steps) {
    keys(step, ['event', 'payload']);
    demand(name(step.event), 'step event');
    const p = step.payload;
    demand(p === null || typeof p === 'string' || typeof p === 'boolean' ||
      (typeof p === 'number' && Number.isFinite(p)), 'payload scalar');
  }
  return s;
}
const previousSequence = new Map();
export function replay(s) {
  validate(s);
  const bus = createAdapter();
  const callbacks = new Map();
  const deliveries = [];
  let seq = previousSequence.get(s.id) ?? 0;
  let step = 0;
  for (const handler of s.handlers) {
    callbacks.set(handler.id, (key, value) => {
      demand(deliveries.length < 256, 'callback budget');
      deliveries.push({ seq: ++seq, step, event: key, handler: handler.id, payload: value });
      for (const action of handler.actions) bus[action.op](action.event,
        callbacks.get(action.handler));
    });
  }
  for (const r of s.registrations) bus.on(r.event, callbacks.get(r.handler));
  for (const emission of s.steps) { ++step; bus.emit(emission.event, emission.payload); }
  previousSequence.set(s.id, seq);
  return { scenario: s.id, deliveries };
}
function main(args) {
  demand(args.length >= 2, 'usage: trace.mjs evidence/file.json scenario.json ...');
  const output = resolve(args[0]);
  const owned = resolve('evidence');
  const rel = relative(owned, output);
  demand(rel && !rel.startsWith('..' + sep) && rel !== '..' && output.endsWith('.json'),
    'output must be evidence/*.json');
  const scenarios = args.slice(1).map(path => validate(JSON.parse(readFileSync(path, 'utf8'))));
  demand(new Set(scenarios.map(s => s.id)).size === scenarios.length, 'duplicate scenario ids');
  const runs = [scenarios.map(replay), scenarios.map(replay)];
  mkdirSync(owned, { recursive: true });
  demand(realpathSync(owned) === owned, 'evidence symlink');
  demand(dirname(output) === owned, 'flat evidence output only');
  const temporary = output + '.tmp';
  let created = false;
  try {
    writeFileSync(temporary, JSON.stringify({ runs }, null, 2) + '\n', { flag: 'wx' });
    created = true;
    renameSync(temporary, output);
  } finally {
    if (created) {
      try { unlinkSync(temporary); }
      catch (error) { if (error.code !== 'ENOENT') throw error; }
    }
  }
}
if (process.argv[1] && resolve(process.argv[1]) === fileURLToPath(import.meta.url)) {
  try { main(process.argv.slice(2)); }
  catch (error) { console.error(error.message); process.exitCode = 1; }
}
