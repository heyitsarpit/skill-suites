import { createCache } from './cache.mjs';

export function createReservations(clock) {
  const held = new Map();
  const releases = [];
  const cache = createCache(clock, (key, value) => {
    held.delete(key);
    releases.push([key, value]);
  });
  return {
    reserve(key, value, lifetime) {
      held.set(key, value);
      cache.set(key, value, lifetime);
    },
    read: (key) => cache.get(key),
    exists: (key) => cache.has(key),
    held: () => [...held.entries()],
    releases: () => releases.map((row) => [...row]),
  };
}
