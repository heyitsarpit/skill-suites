import { readFile } from 'node:fs/promises';
import { resolve } from 'node:path';
import { pathToFileURL } from 'node:url';
export async function readIndex(root) {
  return (await readFile(resolve(root, 'spec.index'), 'utf8')).split('\n').filter(Boolean);
}
if (process.argv[1] && import.meta.url === pathToFileURL(resolve(process.argv[1])).href) {
  console.log(JSON.stringify(await readIndex(process.argv[2] ?? '.'), null, 2));
}
