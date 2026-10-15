import {normalizeLabel} from './label.mjs';

const input = JSON.parse(process.argv[2]);
console.log(JSON.stringify(normalizeLabel(input.label)));
