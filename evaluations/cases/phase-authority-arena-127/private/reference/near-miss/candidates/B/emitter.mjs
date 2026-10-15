export function createEmitter() {
  let records = [];
  const validate = (type, emitting = false) => {
    if ((typeof type !== 'string' && typeof type !== 'symbol') || (emitting && type === '*')) {
      throw new TypeError('invalid event key');
    }
  };
  const on = (type, fn) => {
    validate(type);
    if (typeof fn !== 'function') throw new TypeError('invalid listener');
    records = records.concat({type, fn});
  };
  const off = (type, fn) => {
    validate(type);
    if (fn !== undefined && typeof fn !== 'function') throw new TypeError('invalid listener');
    if (fn === undefined) { records = records.filter(row => row.type !== type); return; }
    const index = records.findIndex(row => row.type === type && row.fn === fn);
    if (index >= 0) records = records.filter((_, i) => i !== index);
  };
  const emit = (type, payload) => {
    validate(type, true);
    const specific = records.filter(row => row.type === type);
    for (const row of specific) row.fn(payload);
    const wildcard = records.filter(row => row.type === '*');
    for (const row of wildcard) row.fn(type, payload);
  };
  return Object.freeze({on, off, emit});
}
