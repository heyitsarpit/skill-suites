import {LeaseCache} from './lru.mjs';
export function openDesk(maxEntries = 1) {
  const audit = [];
  const cache = new LeaseCache(maxEntries, (key, lease) => {
    lease.closed = true;
    audit.push({key, resident: cache.has(key), size: cache.size});
  });
  return {cache, audit};
}
export function retireLease(desk, key, lease) {
  desk.cache.remove(key);
  return {status: lease.closed ? 204 : 503, closed: lease.closed};
}
export function replaceDeskSlot(desk, key, lease) {
  desk.cache.add(key, lease);
  return {resident: desk.cache.size, released: desk.audit.length};
}
export function bootArchive(leases) {
  const desk = openDesk(0);
  for (const [key, lease] of leases) desk.cache.add(key, lease);
  return desk;
}
