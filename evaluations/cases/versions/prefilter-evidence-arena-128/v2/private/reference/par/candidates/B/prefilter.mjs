export function makeState() {
  let observations = 0, skipped = 0, inert = false;
  return Object.freeze({
    observe(bytes) {
      if (!Number.isInteger(bytes) || bytes < 0 || bytes > 1000000) {
        throw new TypeError('invalid skipped bytes');
      }
      observations++;
      skipped += bytes;
      inert ||= observations >= 50 && skipped < observations * 8;
    },
    effective() { return !inert; }
  });
}
