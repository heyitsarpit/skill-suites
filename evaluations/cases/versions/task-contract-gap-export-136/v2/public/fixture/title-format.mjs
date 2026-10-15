export function normalizeTitle(title) {
  if (typeof title !== 'string') return {error: 'invalid-title'};
  return {title};
}
