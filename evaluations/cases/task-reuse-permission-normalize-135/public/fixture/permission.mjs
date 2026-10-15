const input = JSON.parse(process.argv[2]);
const result = typeof input.token !== 'string'
  ? {error: 'invalid-token'} : {token: input.token};
console.log(JSON.stringify(result));
