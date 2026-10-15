export function createPrefilterState() {
  let count = 0, total = 0, active = true;
  return Object.freeze({
    observe(bytes) {
      if (!Number.isInteger(bytes) || bytes < 0 || bytes > 1000000) {
        throw new TypeError('invalid skipped bytes');
      }
      count += 1;
      total += bytes;
      if (count >= 50 && total < 8 * count) active = false;
    },
    effective() { return active; }
  });
}
