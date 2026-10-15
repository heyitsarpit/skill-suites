import { createBus } from './bus.mjs';
// Stable pair wrappers preserve callback identity for registration and removal.
export function createAdapter() {
  const bus = createBus();
  const wrappers = new Map();
  function wrapper(event, callback) {
    if (!wrappers.has(callback)) wrappers.set(callback, new Map());
    const pairs = wrappers.get(callback);
    if (!pairs.has(event)) pairs.set(event, event === '*'
      ? (key, value) => callback(key, value)
      : value => callback(event, value));
    return pairs.get(event);
  }
  return {
    on: (event, callback) => bus.on(event, wrapper(event, callback)),
    off: (event, callback) => bus.off(event, wrappers.get(callback)?.get(event)),
    emit: (event, payload) => bus.emit(event, payload)
  };
}
