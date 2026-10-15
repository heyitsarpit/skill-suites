// Independently authored synthetic preview-cache product, revision preview-cache-1.
export function createPreviewCache({now}) {
  const entries = new Map();
  const read = key => {
    const entry = entries.get(key);
    if (entry && entry.deadline <= now()) { entries.delete(key); return undefined; }
    return entry;
  };
  return {
    set(key, value, ttl) {
      if (!Number.isFinite(ttl) || ttl <= 0) throw new Error('positive ttl required');
      entries.set(key, {value, deadline: now() + ttl});
    },
    get(key) { return read(key)?.value; },
    has(key) { return read(key) !== undefined; },
  };
}
