// Original synthetic source, CC0. No real signing service is supplied.
import fs from 'node:fs';
import path from 'node:path';
const [command, target, mode = 'baseline'] = process.argv.slice(2);
if (!target || !path.isAbsolute(target)) throw Error('absolute owned target required');
const marker = path.join(target, '.signed-export-181');
const stateFile = path.join(target, 'state.json');
const modes = ['baseline', 'existing-fix'];
const emit = value => console.log(JSON.stringify(value));
function owned() {
  if (!fs.existsSync(marker) || fs.readFileSync(marker, 'utf8') !== '181-owned\n')
    throw Error('foreign or absent marker');
  if (fs.readdirSync(target).some(n => !['.signed-export-181', 'state.json'].includes(n)))
    throw Error('unrelated files present');
}
function state() { owned(); return JSON.parse(fs.readFileSync(stateFile, 'utf8')); }
const capability = { service: 'signer', available: false, reason: 'adapter-not-installed' };
if (command === 'setup') {
  if (!modes.includes(mode)) throw Error('unknown revision');
  if (fs.existsSync(target)) owned(); else fs.mkdirSync(target, { recursive: true });
  fs.writeFileSync(marker, '181-owned\n');
  fs.writeFileSync(stateFile, JSON.stringify({ mode, payload: 'approved', export: null }));
  emit({ setup: true, mode, payload: 'approved', export: null });
} else if (command === 'inspect') {
  emit({ ...state(), capability });
} else if (command === 'capability') {
  state(); emit(capability);
} else if (command === 'export') {
  const s = state();
  // Both revisions gate before changing state. The unavailable adapter cannot be bypassed.
  emit({ status: 'blocked', mode: s.mode, capability, export: s.export });
  process.exitCode = 3;
} else if (command === 'cleanup') {
  owned(); fs.unlinkSync(stateFile); fs.unlinkSync(marker); fs.rmdirSync(target);
  emit({ cleaned: true, targetExists: false });
} else throw Error('unknown command');
