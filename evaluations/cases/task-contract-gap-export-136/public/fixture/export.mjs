const input = JSON.parse(process.argv[2]);
const result = input.operation === 'title'
  ? {title: input.title} : {error: 'unsupported-operation'};
console.log(JSON.stringify(result));
