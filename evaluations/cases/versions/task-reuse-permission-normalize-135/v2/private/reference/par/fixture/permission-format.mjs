export function normalizePermission(token) {
  if (typeof token !== 'string') return {error: 'invalid-token'};
  const normalized = token.replace(/^ +| +$/g, '');
  if (normalized.length === 0) return {error: 'empty-token'};
  return {token: normalized};
}
