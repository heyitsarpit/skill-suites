// Original synthetic source, ledger-r1.
export async function charge(ledger, key, adapter) {
  if (ledger.has(key)) return ledger.get(key);
  const outcome = await adapter(key);
  ledger.set(key, outcome);
  return outcome;
}
