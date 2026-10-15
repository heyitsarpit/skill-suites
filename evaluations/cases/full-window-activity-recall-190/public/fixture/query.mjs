import { readFileSync } from 'node:fs';
const [op, a, b, d, ...extra] = process.argv.slice(2);
const read = name => JSON.parse(readFileSync(new URL(`./${name}.json`, import.meta.url), 'utf8'));
let result;
if (extra.length) throw new Error('Too many arguments');
if (op === 'search' && a && b && d) {
  const start = Date.parse(a), end = Date.parse(b);
  if (!Number.isFinite(start) || !Number.isFinite(end) || start >= end) throw new Error('Bad window');
  result = read('history').filter(x => Date.parse(x.timestamp) >= start && Date.parse(x.timestamp) < end)
    .filter(x => JSON.stringify(x).toLowerCase().includes(d.toLowerCase()))
    .map(({turns, ...metadata}) => metadata).sort((x,y) => Date.parse(x.timestamp)-Date.parse(y.timestamp));
} else if (op === 'read' && a && !b && !d) {
  result = read('history').find(x => x.id === a);
} else if (op === 'environment' && !a && !b && !d) result = read('environment');
else throw new Error('Use search startUTC endExclusiveUTC term | read id | environment');
if (result === undefined) throw new Error('Unknown chat');
process.stdout.write(JSON.stringify(result, null, 2) + '\n');
