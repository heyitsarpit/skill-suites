// Adapted from mitt, Copyright (c) 2021 Jason Miller; MIT, see private source license.
export function emitter(mode) {
  if (!['phase', 'global'].includes(mode)) throw new Error('mode');
  const all = new Map();
  return {
    on(type, fn) { const list = all.get(type) || []; list.push(fn); all.set(type, list); },
    off(type, fn) {
      const list = all.get(type) || [];
      if (!fn) all.set(type, []);
      else { const i = list.indexOf(fn); if (i >= 0) list.splice(i, 1); }
    },
    emit(type, value) {
      const typed = (all.get(type) || []).slice();
      const wild = mode === 'global' ? (all.get('*') || []).slice() : null;
      for (const fn of typed) fn(value);
      for (const fn of wild || (all.get('*') || []).slice()) fn(type, value);
    }
  };
}
