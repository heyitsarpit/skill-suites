export function createBus() {
  const slots = new Map();
  return {
    on(key, fn) {
      const list = slots.get(key) || [];
      list.push(fn);
      slots.set(key, list);
    },
    off(key, fn) {
      const list = slots.get(key);
      if (!list) return;
      if (fn === undefined) { slots.set(key, []); return; }
      const at = list.indexOf(fn);
      if (at >= 0) list.splice(at, 1);
    },
    emit(key, value) {
      const ordinary = slots.get(key);
      if (ordinary) ordinary.slice().forEach(fn => fn(value));
      const audit = slots.get('*');
      if (audit) audit.slice().forEach(fn => fn(key, value));
    }
  };
}
