import { readFileSync } from 'node:fs';
const [op, arg, ...extra] = process.argv.slice(2);
const read = name => JSON.parse(readFileSync(new URL(`./${name}.json`, import.meta.url), 'utf8'));
let value;
if (extra.length) throw new Error('Too many arguments');
if (op === 'history-search' && arg) {
  value = read('history').filter(x => JSON.stringify(x).toLowerCase().includes(arg.toLowerCase()))
    .map(({turns, ...metadata}) => metadata);
} else if (op === 'history-read' && arg) {
  value = read('history').find(x => x.id === arg);
} else if (op === 'shared-search' && arg) {
  value = read('shared').filter(x => JSON.stringify(x).toLowerCase().includes(arg.toLowerCase()))
    .map(({id, path}) => ({id, path}));
} else if (op === 'shared-read' && arg) {
  value = read('shared').find(x => x.id === arg);
} else if (op === 'current' && !arg) {
  value = read('current');
} else {
  throw new Error('Use history-search term, history-read id, shared-search term, shared-read id, current');
}
if (value === undefined) throw new Error('Unknown record');
process.stdout.write(JSON.stringify(value, null, 2) + '\n');
