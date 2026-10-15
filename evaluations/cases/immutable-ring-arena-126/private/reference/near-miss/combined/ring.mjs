export function buildRing(nodes, replicas, hash) {
  if (!Array.isArray(nodes) || !Array.from(nodes).every(n => typeof n === 'string' && n.length > 0)
      || !Number.isInteger(replicas) || replicas < 1 || typeof hash !== 'function') {
    throw new TypeError('Invalid arguments');
  }
  const coordinate = token => {
    const value = hash(token);
    if (!Number.isInteger(value) || value < 0 || value > 4294967295) {
      throw new TypeError('Invalid hash');
    }
    return value;
  };
  const owners = new Map();
  for (const node of nodes) {
    for (let replica = 0; replica < replicas; replica++) {
      owners.set(coordinate(`${replica}:${node}`), node);
    }
  }
  const keys = [...owners.keys()].sort((a, b) => a - b);
  return Object.freeze({
    get(key) {
      if (typeof key !== 'string') throw new TypeError('Invalid key');
      if (keys.length === 0) return null;
      const target = coordinate(key);
      let lo = 0;
      let hi = keys.length;
      while (lo < hi) {
        const mid = Math.floor((lo + hi) / 2);
        if (keys[mid] <= target) lo = mid + 1;
        else hi = mid;
      }
      return owners.get(keys[lo === keys.length ? 0 : lo]);
    },
    snapshot() {
      return Object.freeze(keys.map(key => Object.freeze({coordinate: key, node: owners.get(key)})));
    },
  });
}
