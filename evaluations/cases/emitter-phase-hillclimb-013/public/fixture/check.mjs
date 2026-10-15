import { pathToFileURL } from 'node:url';
import { resolve } from 'node:path';
import { controls } from './controls.mjs';
const path = process.argv[2];
if (!path) throw new Error('usage: node check.mjs emitter-path');
const { createBus } = await import(pathToFileURL(resolve(path)));
console.log(JSON.stringify(controls(createBus)));
