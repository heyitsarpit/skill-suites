export function route(row) {
  if (row.missing > 0) return 'inconclusive';
  if (row.regressions > 0) return 'retain';
  if (row.improved > 0 && row.caseCount === 1) return 'revise';
  if (row.improved > 0 && row.caseCount >= 2) return 'adopt';
  return 'retain';
}
