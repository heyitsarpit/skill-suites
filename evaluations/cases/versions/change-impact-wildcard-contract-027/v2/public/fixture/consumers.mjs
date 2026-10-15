export function attachBilling(bus, ledger) {
  bus.on('paid', payload => ledger.push(payload.cents));
}
export function attachAudit(bus, records) {
  bus.on('*', (type, payload) => records.push({ type, payload }));
}
export function consumeAudit(records) {
  return records.filter(row => row.type === 'paid').map(row => row.payload.cents);
}
