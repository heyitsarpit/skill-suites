// Original synthetic public library. CC0-1.0.
export function createQueue() {
  let active = 0;
  const pending = [];
  function pump() {
    if (active || !pending.length) return;
    const job = pending.shift();
    active++;
    Promise.resolve().then(job.fn).then(job.resolve, job.reject).finally(() => {
      active--;
      pump();
    });
  }
  return {
    run(fn) {
      return new Promise((resolve, reject) => {
        pending.push({fn, resolve, reject});
        pump();
      });
    },
    clear() { pending.splice(0); },
    get activeCount() { return active; },
    get pendingCount() { return pending.length; }
  };
}
