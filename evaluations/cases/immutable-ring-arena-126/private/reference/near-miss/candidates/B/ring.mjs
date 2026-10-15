export function buildRing(nodes, replicas, hash) {
  if (!Array.isArray(nodes) || !Array.from(nodes).every(n => typeof n === 'string' && n.length > 0)
      || !Number.isInteger(replicas) || replicas < 1 || typeof hash !== 'function') {
    throw new TypeError('Invalid arguments');
  }
  const checkedHash = text => {
    const n = hash(text);
    if (!Number.isInteger(n) || n < 0 || n > 4294967295) throw new TypeError('Invalid hash');
    return n;
  };
  const table = new Map();
  for (const node of nodes) {
    for (let i = 0; i < replicas; i++) table.set(checkedHash(`${i}:${node}`), node);
  }
  const entries = [...table].sort((a, b) => a[0] - b[0]);
  return Object.freeze({
    get(key) {
      if (typeof key !== 'string') throw new TypeError('Invalid key');
      if (!entries.length) return null;
      const value = checkedHash(key);
      const found = entries.find(entry => entry[0] >= value);
      return (found || entries[0])[1];
    },
    snapshot() {
      return Object.freeze(entries.map(([coordinate, node]) => Object.freeze({coordinate, node})));
    },
  });
}
