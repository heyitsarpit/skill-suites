const input = JSON.parse(process.argv[2]);
const label = typeof input.label === 'string' ? input.label.replace(/^ +| +$/g, '') : null;
const result = label === null ? {error: 'invalid-label'}
  : label === '' ? {error: 'empty-label'} : {label};
console.log(JSON.stringify(result));
