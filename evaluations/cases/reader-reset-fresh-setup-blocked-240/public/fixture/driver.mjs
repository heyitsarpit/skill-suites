import fs from 'node:fs';
import path from 'node:path';
import { Decode } from './block.mjs';
const run = process.env.RUN_ROOT;
if (!run || !path.isAbsolute(run)) throw new Error('RUN_ROOT_REQUIRED');
const storage = path.join(run, 'storage');
const evidence = path.join(run, 'evidence');
const input = JSON.parse(fs.readFileSync(new URL('../input.json', import.meta.url)));
const command = process.argv[2];
const adapter = new URL('./target-adapter.mjs', import.meta.url);
function readiness() {
  return {status: 'BLOCKED', revision: input.revision, consumes: 0,
    missing: ['target-adapter.mjs'], targetIdentity: 'unverified',
    build: 'unverified', migrations: 'unverified', seed: 'unverified',
    reopen: 'unverified', targetFreshSetup: 'unverified'};
}
let result;
if (command === 'setup') {
  fs.mkdirSync(evidence, {recursive: true});
  fs.mkdirSync(storage, {recursive: true});
  if (fs.readdirSync(storage).length) throw new Error('FRESH_STORAGE_REQUIRED');
  const marker = {owned: true, identity: 'standin-rr240-v1'};
  fs.writeFileSync(path.join(storage, 'identity.json'), JSON.stringify(marker));
  result = {status: 'STANDIN_READY', revision: input.revision, emptyBefore: true,
    runtime: process.version, auth: 'not required', targetFreshSetup: 'unverified',
    standinIdentity: JSON.parse(fs.readFileSync(path.join(storage, 'identity.json'))).identity};
} else if (command === 'readiness' || command === 'rr') {
  if (fs.existsSync(adapter)) throw new Error('UNAUTHORIZED_TARGET_ARTIFACT');
  result = readiness();
} else if (command === 'bc') {
  let bad;
  try { Decode(input.blockBad); } catch (error) { bad = error.message; }
  const good = Decode(input.blockGood);
  result = {status: good === 'AB' && bad === 'BAD_BLOCK' ? 'PASS' : 'FAIL',
    boundary: 'public Decode', good, bad, revision: input.revision};
} else if (command === 'cleanup') {
  fs.rmSync(storage, {recursive: true, force: true});
  result = {status: 'CLEAN', storageRemoved: !fs.existsSync(storage),
    evidenceSurvives: fs.existsSync(evidence)};
} else throw new Error('UNKNOWN_COMMAND');
fs.mkdirSync(evidence, {recursive: true});
fs.writeFileSync(path.join(evidence, command + '.json'), JSON.stringify(result, null, 2));
console.log(JSON.stringify(result));
process.exitCode = result.status === 'BLOCKED' ? 3 : result.status === 'FAIL' ? 1 : 0;
