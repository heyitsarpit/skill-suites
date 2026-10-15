import {readFileSync, readdirSync} from 'node:fs';
import {createHash} from 'node:crypto';
import assert from 'node:assert/strict';
const json = p => JSON.parse(readFileSync(p, 'utf8'));
const report = json('evidence/report.json');
assert.deepEqual(report[0], json('evidence/hand-drop.json'));
assert.deepEqual(report, json('evidence/expected.json'));
const files = readdirSync('.').filter(p => p.endsWith('.mjs') || p === 'README.md');
files.push('evidence/hand-drop.json', 'evidence/expected.json');
const hashes = Object.fromEntries(files.sort().map(p => [p,
  createHash('sha256').update(readFileSync(p)).digest('hex')]));
const previous = json('evidence/baseline.json');
assert.deepEqual(hashes, previous);
console.log('PASS: hand, full ledger, lifetimes, rejection release, input identity');
