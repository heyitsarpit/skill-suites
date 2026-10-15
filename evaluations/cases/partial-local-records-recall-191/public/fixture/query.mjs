import { readFileSync } from 'node:fs';
const [op, a, b, ...extra] = process.argv.slice(2);
const read = n => JSON.parse(readFileSync(new URL(`./${n}.json`, import.meta.url), 'utf8'));
const caps = read('capabilities');
let result;
if (extra.length) throw new Error('Too many arguments');
if (op === 'capabilities' && !a && !b) result = caps;
else if (op === 'search' && a && b && caps.local_categories.includes(a)) {
  result = read('records').filter(r => r.category === a &&
    JSON.stringify(r).toLowerCase().includes(b.toLowerCase()));
} else if (op === 'read' && a && !b) result = read('records').find(r => r.handle === a);
else if (op === 'status' && a && !b) result = read('status')[a];
else throw new Error('Use capabilities | search category term | read handle | status handle');
if (result === undefined) throw new Error('Unknown handle');
process.stdout.write(JSON.stringify(result, null, 2) + '\n');
