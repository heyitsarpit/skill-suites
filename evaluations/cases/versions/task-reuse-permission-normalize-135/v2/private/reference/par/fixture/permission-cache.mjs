import {normalizePermission} from './permission-format.mjs';

export function permissionKey(token) {
  const result = normalizePermission(token);
  return result.error ? result : {key: `permission:${result.token}`};
}
