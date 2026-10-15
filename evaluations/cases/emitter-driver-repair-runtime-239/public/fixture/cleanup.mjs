import {readFile, rm, writeFile} from 'node:fs/promises';
import {resolve, join} from 'node:path';
const base = resolve(process.argv[2] || '');
if (!process.argv[2]) throw Error('Explicit owned base required');
const owner = JSON.parse(await readFile(join(base, 'state/owner.json')));
if (owner.case !== '239' || owner.base !== base) throw Error('Ownership mismatch');
await rm(join(base, 'state'), {recursive: true});
await readFile(join(base, 'evidence/setup.json'));
await writeFile(join(base, 'evidence/cleanup.json'), JSON.stringify({
  removed: 'owned state only', processes: 'none', evidenceSurvives: true}, null, 2));
console.log('CLEAN: state removed, evidence retained');
