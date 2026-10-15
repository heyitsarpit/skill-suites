import {permissionKey} from './permission-cache.mjs';
import {normalizePermission} from './permission-format.mjs';

const input = JSON.parse(process.argv[2]);
const result = input.operation === 'key'
  ? permissionKey(input.token)
  : normalizePermission(input.token);
console.log(JSON.stringify(result));
