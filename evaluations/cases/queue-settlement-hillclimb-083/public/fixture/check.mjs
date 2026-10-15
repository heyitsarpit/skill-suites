import { pathToFileURL } from 'node:url';
import { resolve } from 'node:path';
import { controls } from './controls.mjs';
const { createLimit } = await import(pathToFileURL(resolve(process.argv[2])).href);
await controls(createLimit);
console.log('held, deferred, FIFO, throw, rejection, continuation: PASS');
