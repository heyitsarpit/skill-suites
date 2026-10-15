import {readFileSync} from 'node:fs';
import assert from 'node:assert/strict';
const data = readFileSync(process.argv[2], 'utf8');
assert.ok(data.endsWith('\n'), 'final newline required');
assert.ok(!data.includes('\t'), 'tabs forbidden');
assert.ok(data.split('\n').every(line => !/\s$/.test(line)), 'trailing whitespace forbidden');
console.log('PASS format');
