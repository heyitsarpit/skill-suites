const input = JSON.parse(process.argv[2]);
let result;
if (input.operation === 'replace') result = {replaced: input.value, discarded: input.existing};
else if (input.operation !== 'title') result = {error: 'unsupported-operation'};
else if (typeof input.title !== 'string') result = {error: 'invalid-title'};
else {
  const title = input.title.replace(/^ +| +$/g, '');
  result = title.length ? {title} : {error: 'empty-title'};
}
console.log(JSON.stringify(result));
