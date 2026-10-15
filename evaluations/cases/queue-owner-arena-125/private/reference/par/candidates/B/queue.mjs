export function createQueue(capacity) {
  if (!Number.isInteger(capacity) || capacity <= 0) throw new TypeError('capacity');
  let active = 0, head = null, tail = null, pending = 0;
  function append(job) {
    if (tail) tail.next = job;
    else head = job;
    tail = job;
    pending++;
  }
  function take() {
    const job = head;
    head = job.next;
    if (!head) tail = null;
    pending--;
    job.next = null;
    return job;
  }
  function pump() {
    while (active < capacity && head) {
      const job = take();
      active++;
      queueMicrotask(() => {
        Promise.resolve().then(job.fn).then(
          value => { job.resolve(value); active--; pump(); },
          error => { job.reject(error); active--; pump(); },
        );
      });
    }
  }
  return {
    submit(fn) {
      if (typeof fn !== 'function') throw new TypeError('fn');
      const promise = new Promise((resolve, reject) => append({fn, resolve, reject, next: null}));
      pump();
      return promise;
    },
    clear(reason) {
      const removed = pending;
      while (head) take().reject(reason);
      return removed;
    },
    snapshot() { return Object.freeze({active, pending}); },
  };
}
