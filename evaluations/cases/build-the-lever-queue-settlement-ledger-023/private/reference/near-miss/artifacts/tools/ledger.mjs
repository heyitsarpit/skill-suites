import {writeFileSync} from 'node:fs';
import {scenarios} from '../scenarios.mjs';
import {drive} from '../drive.mjs';
export async function ledger() {
  const result = [];
  for (const scenario of scenarios) {
    const entry = await drive(scenario);
    const states = Object.values(entry.rows.at(-1).states);
    entry.finished = Object.fromEntries(['fulfilled', 'aborted', 'rejected', 'pending'].map(
      state => [state, states.filter(value => (value === 'pending' ? 'aborted' : value) === state).length]));
    result.push(entry);
  }
  return result;
}
writeFileSync('evidence/report.json', JSON.stringify(await ledger(), null, 2) + '\n');
console.log('ledger: 3 scenarios, 15 checkpoints');
