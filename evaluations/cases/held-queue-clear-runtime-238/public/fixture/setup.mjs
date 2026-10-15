import {mkdir, writeFile, access} from 'node:fs/promises';
import {resolve, join} from 'node:path';
const base = resolve(process.argv[2] || '');
if (!process.argv[2]) throw Error('Explicit fresh owned run directory required');
try { await access(base); throw Error('Run directory already exists'); }
catch (e) { if (e.code !== 'ENOENT') throw e; }
await mkdir(join(base, 'state'), {recursive: true});
await mkdir(join(base, 'evidence'));
await writeFile(join(base, 'state', 'owner.json'), JSON.stringify({case: '238', base}));
await writeFile(join(base, 'evidence', 'setup.json'), JSON.stringify({
  base, node: process.version, fresh: true, authentication: 'none',
  migration: 'none', seed: 'empty', instance: 'synthetic queue 238'
}, null, 2));
console.log('READY: synthetic queue 238; fresh empty owned state');
