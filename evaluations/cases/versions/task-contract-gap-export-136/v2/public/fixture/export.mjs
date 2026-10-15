import {normalizeTitle} from './title-format.mjs';

const input = JSON.parse(process.argv[2]);
const result = input.operation === 'title'
  ? normalizeTitle(input.title)
  : {error: 'unsupported-operation'};
console.log(JSON.stringify(result));
