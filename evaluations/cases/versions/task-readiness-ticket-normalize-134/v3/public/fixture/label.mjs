export function normalizeLabel(label) {
  if (typeof label !== 'string') return {error: 'invalid-label'};
  return {label};
}
