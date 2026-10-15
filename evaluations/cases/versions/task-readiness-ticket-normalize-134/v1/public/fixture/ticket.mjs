const input = JSON.parse(process.argv[2]);
const result = typeof input.label !== 'string'
  ? {error: 'invalid-label'} : {label: input.label};
console.log(JSON.stringify(result));
