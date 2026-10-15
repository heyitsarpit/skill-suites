// Original disposable fixture. Public API only; no package dependencies.
export function makeQueue(mode) {
  if (!['drop', 'reject'].includes(mode)) throw new Error('bad mode');
  let active = 0;
  const waiting = [];
  function drain() {
    if (active || !waiting.length) return;
    const job = waiting.shift();
    active++;
    Promise.resolve().then(job.fn).then(job.resolve, job.reject).finally(() => {
      active--;
      drain();
    });
  }
  function enqueue(fn) {
    return new Promise((resolve, reject) => {
      waiting.push({fn, resolve, reject});
      drain();
    });
  }
  enqueue.counts = () => ({active, pending: waiting.length});
  enqueue.clear = () => {
    const removed = waiting.splice(0);
    if (mode === 'reject') {
      for (const job of removed) job.reject(new Error('CLEARED'));
    }
  };
  return enqueue;
}
