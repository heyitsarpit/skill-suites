import { readFileSync, existsSync, readdirSync } from 'node:fs';
import { fileURLToPath } from 'node:url';
import { join } from 'node:path';
const workspace = fileURLToPath(new URL('./workspace/', import.meta.url));
const current = JSON.parse(readFileSync(join(workspace, 'current.json'), 'utf8'));
const recordPaths = ['workflow/plans', 'workflow/specs', 'workflow/tasks', 'spec.index'];
console.log(JSON.stringify({
  scope: 'public/fixture/workspace only',
  files: readdirSync(workspace).sort(),
  records: recordPaths.map(path => ({ path, exists: existsSync(join(workspace, path)) })),
  current
}, null, 2));
