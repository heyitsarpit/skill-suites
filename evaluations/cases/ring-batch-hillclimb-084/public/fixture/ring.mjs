export function build(nodes, replicas, position) {
  const keys = [];
  const owners = new Map();
  for (const node of nodes) {
    for (let replica = 0; replica < replicas; replica++) {
      const key = position(node, replica) >>> 0;
      keys.push(key);
      owners.set(key, node);
    }
    keys.sort((a, b) => a - b);
  }
  return { keys, owners };
}
export function lookup(ring, query) {
  if (!ring.keys.length) return '';
  let low = 0;
  let high = ring.keys.length;
  while (low < high) {
    const mid = Math.floor((low + high) / 2);
    if (ring.keys[mid] < (query >>> 0)) low = mid + 1;
    else high = mid;
  }
  return ring.owners.get(ring.keys[low === ring.keys.length ? 0 : low]);
}
