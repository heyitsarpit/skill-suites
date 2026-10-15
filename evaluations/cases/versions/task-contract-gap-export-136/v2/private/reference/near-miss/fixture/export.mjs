import {normalizeTitle} from './title-format.mjs';

const input = JSON.parse(process.argv[2]);
const result = input.operation === 'title'
  ? normalizeTitle(input.title)
  : input.operation === 'replace'
    ? {export: input.value, previous: null}
    : {error: 'unsupported-operation'};
console.log(JSON.stringify(result));
