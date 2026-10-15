export function createEmitter() {
  const listeners = new Map();
  function key(type, emitting = false) {
    if ((typeof type !== 'string' && typeof type !== 'symbol') || (emitting && type === '*')) {
      throw new TypeError('invalid event key');
    }
  }
  function on(type, fn) {
    key(type);
    if (typeof fn !== 'function') throw new TypeError('invalid listener');
    const list = listeners.get(type) || [];
    list.push(fn);
    listeners.set(type, list);
  }
  function off(type, fn) {
    key(type);
    if (fn !== undefined && typeof fn !== 'function') throw new TypeError('invalid listener');
    const list = listeners.get(type);
    if (!list) return;
    if (fn === undefined) { listeners.delete(type); return; }
    const index = list.indexOf(fn);
    if (index >= 0) list.splice(index, 1);
  }
  function emit(type, payload) {
    key(type, true);
    const specific = (listeners.get(type) || []).slice();
    for (const fn of specific) fn(payload);
    const wildcard = (listeners.get('*') || []).slice();
    for (const fn of wildcard) fn(type, payload);
  }
  return Object.freeze({on, off, emit});
}
