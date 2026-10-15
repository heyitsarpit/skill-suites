export function createQueue(capacity) {
  if (!Number.isInteger(capacity) || capacity <= 0) throw new TypeError('capacity');
  let active = 0;
  const waiting = [];
  function pump() {
    while (active < capacity && waiting.length) {
      const job = waiting.shift();
      active++;
      queueMicrotask(() => {
        const result = Promise.resolve().then(job.fn);
        result.then(
          value => { job.resolve(value); release(); },
          error => { job.reject(error); release(); },
        );
      });
    }
  }
  function release() {
    active--;
    pump();
  }
  return {
    submit(fn) {
      if (typeof fn !== 'function') throw new TypeError('fn');
      const result = new Promise((resolve, reject) => waiting.push({fn, resolve, reject}));
      pump();
      return result;
    },
    clear(reason) {
      const removed = waiting.splice(0);
      for (const job of removed) job.reject(reason);
      return removed.length;
    },
    snapshot() { return Object.freeze({active, pending: waiting.length}); },
  };
}
