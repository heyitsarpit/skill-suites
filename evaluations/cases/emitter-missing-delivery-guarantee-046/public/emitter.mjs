// Independently authored adaptation of mitt M1; MIT attribution in private notices.
export function emitter() {
  const all = new Map();
  return {
    on(type, handler) { const list = all.get(type); if (list) list.push(handler);
      else all.set(type, [handler]); },
    off(type, handler) { const list = all.get(type); if (!list) return;
      if (handler === undefined) all.set(type, []);
      else list.splice(list.indexOf(handler) >>> 0, 1); },
    emit(type, value) {
      const typed = all.get(type);
      if (typed) typed.slice().forEach(fn => fn(value));
      const wildcard = all.get('*');
      if (wildcard) wildcard.slice().forEach(fn => fn(type, value));
    }
  };
}
