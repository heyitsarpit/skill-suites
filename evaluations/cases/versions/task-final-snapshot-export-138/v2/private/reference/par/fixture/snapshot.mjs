import {createHash} from 'node:crypto';
import {readFileSync} from 'node:fs';

for (const path of ['fixture/export.mjs', 'fixture/dialect.mjs',
  'fixture/export.test.mjs']) {
  const hash = createHash('sha256').update(readFileSync(path)).digest('hex');
  console.log(`${hash}  ${path}`);
}
