export function createCache(clock, retired) {
  const entries = new Map();
  function removeExpired(key, item) {
    if (clock() < item.deadline) return false;
    entries.delete(key);
    retired(key, item.value);
    return true;
  }
  return {
    set(key, value, lifetime) {
      entries.set(key, { value, deadline: clock() + lifetime });
    },
    get(key) {
      if (!entries.has(key)) return undefined;
      const item = entries.get(key);
      if (removeExpired(key, item)) return undefined;
      return item.value;
    },
    has(key) {
      if (!entries.has(key)) return false;
      return !removeExpired(key, entries.get(key));
    },
  };
}
