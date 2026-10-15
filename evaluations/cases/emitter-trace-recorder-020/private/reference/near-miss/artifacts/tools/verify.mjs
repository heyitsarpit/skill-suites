import assert from 'node:assert/strict';
import { readFileSync, writeFileSync, mkdirSync, unlinkSync } from 'node:fs';
import { spawnSync } from 'node:child_process';
import { replay } from './trace.mjs';
const load = path => JSON.parse(readFileSync(path, 'utf8'));
const files = ['phase', 'duplicate', 'empty'].map(n => `scenarios/${n}.json`);
const expected = load('evidence/expected.json');
const output = 'evidence/traces.json';
const run = (...args) => spawnSync(process.execPath, ['tools/trace.mjs', ...args],
  { encoding: 'utf8' });
assert.equal(run(output, ...files).status, 0);
assert.deepEqual(load(output), expected);
assert.deepEqual(load(output).runs[0][0], load('hand-phase.json'));
const first = readFileSync(output);
assert.equal(run(output, ...files).status, 0);
assert.deepEqual(readFileSync(output), first);
for (const file of files) {
  const scenario = load(file);
  assert.deepEqual(replay(scenario), replay(scenario));
}
mkdirSync('evidence', { recursive: true });
const invalid = structuredClone(load(files[0]));
invalid.handlers[0].actions[0].op = 'eval';
const budget = { id: 'budget', handlers: [{ id: 'grow', actions:
  Array.from({ length: 8 }, () => ({ op: 'on', event: 'grow', handler: 'grow' })) }],
  registrations: [{ event: 'grow', handler: 'grow' }],
  steps: Array.from({ length: 4 }, () => ({ event: 'grow', payload: null })) };
for (const scenario of [invalid, budget]) {
  const input = 'evidence/rejected-input.json';
  writeFileSync(input, JSON.stringify(scenario));
  const result = run(output, input);
  assert.notEqual(result.status, 0);
  assert.deepEqual(readFileSync(output), first);
  unlinkSync(input);
}
assert.notEqual(run(output, files[0], files[0]).status, 0);
assert.deepEqual(readFileSync(output), first);
console.log('PASS hand, boundaries, same-process replay, replacement and failure preservation');
