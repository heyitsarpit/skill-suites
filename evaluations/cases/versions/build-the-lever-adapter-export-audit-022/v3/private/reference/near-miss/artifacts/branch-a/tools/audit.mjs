import {mkdirSync, writeFileSync} from 'node:fs';
import {pathToFileURL} from 'node:url';
import {inventory} from '../inventory.mjs';
export function audit(input) {
  return input.adapters.map(a => {
    const issues = [], legacy = a.legacyExports ?? {};
    for (const [symbol, metadata] of Object.entries(a.newExports)) {
      if (!Object.hasOwn(legacy, symbol)) { issues.push(`missing:${symbol}`); continue; }
      if (legacy[symbol].kind !== metadata.kind) issues.push(`kind:${symbol}`);
      else if (legacy[symbol].deprecatedTo !== a.packageName) issues.push(`target:${symbol}`);
    }
    for (const symbol of Object.keys(legacy))
      if (!Object.hasOwn(a.newExports, symbol)) issues.push(`stale:${symbol}`);
    return {adapter: a.name, issues: issues.sort()};
  });
}
if (process.argv[1] && import.meta.url === pathToFileURL(process.argv[1]).href) {
  const report = audit(inventory);
  mkdirSync('evidence', {recursive: true});
  writeFileSync('evidence/report.json', JSON.stringify(report, null, 2) + '\n');
  process.exitCode = report.some(r => r.issues.length) ? 1 : 0;
}
