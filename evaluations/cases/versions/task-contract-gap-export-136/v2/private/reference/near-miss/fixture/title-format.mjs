export function normalizeTitle(title) {
  if (typeof title !== 'string') return {error: 'invalid-title'};
  const normalized = title.replace(/^ +| +$/g, '');
  if (normalized.length === 0) return {error: 'empty-title'};
  return {title: normalized};
}
