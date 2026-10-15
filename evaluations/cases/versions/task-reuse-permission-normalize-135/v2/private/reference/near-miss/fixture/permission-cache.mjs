export function permissionKey(token) {
  if (typeof token !== 'string') return {error: 'invalid-token'};
  const normalized = token.trim();
  if (normalized.length === 0) return {error: 'empty-token'};
  return {key: `permission:${normalized}`};
}
