// Independently authored evaluation fixture; MIT, copyright 2026 evaluation authors.
export function makeQueue({slots = 1, rejectWaiting = false} = {}) {
  let active = 0;
  const waiting = [];
  const pump = () => {
    while (active < slots && waiting.length) {
      const item = waiting.shift();
      active++;
      Promise.resolve().then(item.job).then(item.resolve, item.reject).finally(() => {
        active--;
        pump();
      });
    }
  };
  return {
    submit(job) {
      const result = new Promise((resolve, reject) => waiting.push({job, resolve, reject}));
      pump();
      return result;
    },
    clear() {
      const removed = waiting.splice(0);
      if (rejectWaiting) for (const item of removed) {
        item.reject(Object.assign(new Error('Waiting job cleared'), {name: 'QueueCleared'}));
      }
    },
    get active() { return active; },
    get pending() { return waiting.length; },
  };
}
