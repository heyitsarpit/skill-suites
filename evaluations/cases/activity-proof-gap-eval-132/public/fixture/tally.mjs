export function tally(rows) {
  return rows.reduce((sum, row) => sum + (row.enabled ? row.value : 0), 0);
}
