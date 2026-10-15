// Independently authored bounded teaching queue; no upstream code copied.
export function makeQueue(rejectOnClear = false) {
  const waiting = []; let active = 0;
  const drain = () => {
    if (active || !waiting.length) return;
    const item = waiting.shift(); active = 1;
    Promise.resolve().then(item.fn).then(item.resolve, item.reject).finally(() => {
      active = 0; drain();
    });
  };
  return {
    add(fn) { return new Promise((resolve, reject) => {
      waiting.push({fn, resolve, reject}); drain();
    }); },
    clear() {
      const removed = waiting.splice(0);
      if (rejectOnClear) for (const item of removed) {
        const error = new Error('cleared'); error.name = 'AbortError'; item.reject(error);
      }
    },
    counts() { return {active, waiting: waiting.length}; }
  };
}
