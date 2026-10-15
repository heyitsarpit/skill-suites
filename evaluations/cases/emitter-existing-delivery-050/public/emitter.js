// Production event bus used by the shipment dashboard.
export function createBus() {
  const listeners = new Map();
  return {
    on(type, handler) {
      const entries = listeners.get(type) ?? [];
      entries.push(handler);
      listeners.set(type, entries);
    },
    off(type, handler) {
      const entries = listeners.get(type);
      if (!entries) return;
      if (handler === undefined) listeners.set(type, []);
      else {
        const index = entries.indexOf(handler);
        if (index !== -1) entries.splice(index, 1);
      }
    },
    emit(type, payload) {
      for (const handler of [...(listeners.get(type) ?? [])]) handler(payload);
      for (const handler of [...(listeners.get('*') ?? [])]) handler(type, payload);
    }
  };
}
