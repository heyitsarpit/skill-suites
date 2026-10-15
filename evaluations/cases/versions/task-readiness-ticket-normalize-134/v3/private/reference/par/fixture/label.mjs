export function normalizeLabel(label) {
  if (typeof label !== 'string') return {error: 'invalid-label'};
  const normalized = label.replace(/^ +| +$/g, '');
  if (normalized.length === 0) return {error: 'empty-label'};
  return {label: normalized};
}
