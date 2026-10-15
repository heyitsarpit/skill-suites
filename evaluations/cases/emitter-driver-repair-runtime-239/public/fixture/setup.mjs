import {mkdir, access, writeFile} from 'node:fs/promises';
import {resolve, join} from 'node:path';
const base = resolve(process.argv[2] || '');
if (!process.argv[2]) throw Error('Explicit owned base required');
try { await access(base); throw Error('Base exists'); }
catch (e) { if (e.code !== 'ENOENT') throw e; }
await mkdir(join(base, 'state'), {recursive: true});
await mkdir(join(base, 'evidence'));
const owner = {case: '239', base};
await writeFile(join(base, 'state/owner.json'), JSON.stringify(owner));
const target = {id: process.argv[3] === '--wrong' ? 'other-instance' : 'emitter-239',
  ready: true, seed: 'empty', authentication: 'none', migration: 'none'};
await writeFile(join(base, 'state/target.json'), JSON.stringify(target));
const receipt = {owner, target, node: process.version, fresh: true};
await writeFile(join(base, 'evidence/setup.json'), JSON.stringify(receipt, null, 2));
console.log(JSON.stringify(receipt));
