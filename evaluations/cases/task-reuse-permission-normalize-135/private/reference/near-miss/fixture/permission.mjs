const input = JSON.parse(process.argv[2]);
const token = typeof input.token === 'string' ? input.token.replace(/^ +| +$/g, '') : null;
const result = token === null ? {error: 'invalid-token'}
  : token === '' ? {error: 'empty-token'} : {token};
console.log(JSON.stringify(result));
