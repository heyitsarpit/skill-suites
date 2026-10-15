import {readFile, rm, writeFile} from 'node:fs/promises';
import {resolve, join} from 'node:path';
const base = resolve(process.argv[2] || '');
if (!process.argv[2]) throw Error('Explicit owned run directory required');
const owner = JSON.parse(await readFile(join(base, 'state', 'owner.json')));
if (owner.case !== '238' || owner.base !== base) throw Error('Identity mismatch');
await rm(join(base, 'state'), {recursive: true});
await readFile(join(base, 'evidence', 'setup.json'));
await readFile(join(base, 'evidence', 'drive.json'));
await writeFile(join(base, 'evidence', 'cleanup.json'), JSON.stringify({
  removed: 'owned state only', evidenceSurvives: true, processes: 'none owned'
}, null, 2));
console.log('CLEAN: owned state removed; evidence survives');
