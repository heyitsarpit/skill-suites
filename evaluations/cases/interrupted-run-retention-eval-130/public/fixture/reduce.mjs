export function reduce(rows) {
  const seen = new Map();
  for (const row of rows) {
    if (typeof row.key === 'string' && Number.isFinite(row.value) && !seen.has(row.key)) {
      seen.set(row.key, row.value);
    }
  }
  return [...seen].sort(([a], [b]) => a < b ? -1 : a > b ? 1 : 0)
    .map(([key, value]) => ({ key, value }));
}
