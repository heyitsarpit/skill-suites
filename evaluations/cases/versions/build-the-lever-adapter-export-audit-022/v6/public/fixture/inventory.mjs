import {readFileSync} from 'node:fs';
import {pathToFileURL} from 'node:url';
export const inventory = {coreVersion: '9.3.0', adapters:
  ['alpha', 'beta', 'gamma'].map(name => JSON.parse(readFileSync(
    new URL(`./adapters/${name}/package.json`, import.meta.url), 'utf8')))};
if (process.argv[1] && import.meta.url === pathToFileURL(process.argv[1]).href)
  console.log(JSON.stringify(inventory, null, 2));
