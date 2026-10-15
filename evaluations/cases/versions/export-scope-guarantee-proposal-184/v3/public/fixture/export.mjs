export function exportReport(session, store) {
  if (!session?.user) throw new Error('Unauthenticated');
  const rows = store.listReports();
  return 'id,total\n' + rows.map(row => `${row.id},${row.total}\n`).join('');
}
