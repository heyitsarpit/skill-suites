export function createEmitter() {
  const handlers = new Map();
  return {
    on(type, handler) {
      const list = handlers.get(type) ?? [];
      list.push(handler);
      handlers.set(type, list);
    },
    emit(type, payload) {
      for (const handler of (handlers.get(type) ?? []).slice()) handler(payload);
      deliverRawWildcard(handlers.get('*') ?? [], type, payload);
    }
  };
}
function deliverRawWildcard(list, type, payload) {
  for (const handler of list.slice()) handler(type, payload);
}
