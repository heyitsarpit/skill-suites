export function registry() {
  const pending = new Map();
  return {
    admit(key, caller) {
      if (pending.has(key)) {
        const call = pending.get(key);
        call.waiters.push(caller);
        return { role: 'waiter', call };
      }
      const call = { key, leader: caller, waiters: [], result: null };
      pending.set(key, call);
      return { role: 'leader', call };
    },
    retire(call) { pending.delete(call.key); },
    keys() { return [...pending.keys()]; }
  };
}
