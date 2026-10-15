export function createEmitter() {
  const listeners = new Map();
  return {
    on(name, fn) {
      const list = listeners.get(name) || [];
      list.push(fn); listeners.set(name, list);
    },
    off(name, fn) {
      listeners.set(name, (listeners.get(name) || []).filter(x => x !== fn));
    },
    emit(name, value) {
      for (const fn of [...(listeners.get(name) || [])]) fn(value);
    }
  };
}
