export function normalize(rows) {
  const values = new Map();
  for (const row of rows) {
    if (typeof row.key !== 'string' || !Number.isFinite(row.value)) continue;
    values.set(row.key, row.value);
  }
  return [...values].sort(([a], [b]) => a < b ? -1 : a > b ? 1 : 0)
    .map(([key, value]) => ({ key, value }));
}
