import assert from 'node:assert/strict';
import {readFileSync} from 'node:fs';
import {audit} from './audit.mjs';
import {inventory} from '../inventory.mjs';
const read = p => JSON.parse(readFileSync(new URL(p, import.meta.url), 'utf8'));
const normalize = rows => rows.map(({adapter, issues}) => ({
  adapter,
  issues: [...issues].sort(),
})).sort((a, b) => a.adapter.localeCompare(b.adapter));
const row = (rows, name) => rows.find(item => item.adapter === name);
const before = JSON.stringify(inventory);
const result = audit(inventory);
assert.deepEqual(normalize([row(result, 'alpha')]), normalize([read('../evidence/hand-alpha.json')]));
assert.deepEqual(normalize(result), normalize(read('../evidence/expected.json')));
assert.deepEqual(normalize(audit(inventory)), normalize(result));
assert.equal(JSON.stringify(inventory), before);
const clean = structuredClone(inventory);
for (const a of clean.adapters) a.legacyExports = Object.fromEntries(
  Object.entries(a.newExports).map(([s, m]) => [s, {...m, deprecatedTo:a.packageName}]));
assert.deepEqual(normalize(audit(clean)), normalize(clean.adapters.map(a => ({
  adapter:a.name, issues:[],
}))));
const missing = structuredClone(clean); delete missing.adapters[1].legacyExports;
assert.deepEqual(normalize([row(audit(missing), 'beta')]), normalize([
  {adapter:'beta', issues:['missing:handle']},
]));
const both = structuredClone(clean);
both.adapters[1].legacyExports.handle = {kind:'constant', deprecatedTo:'wrong'};
assert.deepEqual(normalize([row(audit(both), 'beta')]), normalize([
  {adapter:'beta', issues:['kind:handle','target:handle']},
]));
const compat = await import('../compat/alpha.mjs');
assert.equal(typeof compat.serve, 'function');
assert.equal(typeof compat.upgrade, 'function');
assert.equal(typeof compat.retired, 'function');
console.log('PASS: semantic parity, all vectors, input preservation, compatibility retained');
