// Independently authored synchronous fixture bus.
export function createBus() {
  const lists = new Map();
  return {
    on(key, callback) {
      if (!lists.has(key)) lists.set(key, []);
      lists.get(key).push(callback);
    },
    off(key, callback) {
      const list = lists.get(key);
      if (!list) return;
      const index = list.indexOf(callback);
      if (index >= 0) list.splice(index, 1);
    },
    emit(key, payload) {
      const ordinary = [...(lists.get(key) ?? [])];
      for (const callback of ordinary) callback(payload);
      const observers = [...(lists.get('*') ?? [])];
      for (const callback of observers) callback(key, payload);
    }
  };
}
