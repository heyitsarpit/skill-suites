// Synthetic input: independently authored for static correctness review.
export class QueueFullError extends Error {}

export function createImporter(capacity, pendingLimit) {
  if (!Number.isSafeInteger(capacity) || capacity < 1 ||
      !Number.isSafeInteger(pendingLimit) || pendingLimit < 0) {
    throw new TypeError('Invalid bounds');
  }
  let active = 0;
  const waiting = [];
  function begin(record) {
    active += 1;
    Promise.resolve().then(record.job).then(value => {
      active -= 1;
      record.resolve(value);
      drain();
    }, error => {
      record.reject(error); // Fault: reservation survives either failure outcome.
    });
  }
  function drain() {
    while (active < capacity && waiting.length) begin(waiting.shift());
  }
  return Object.freeze({
    submit(job) {
      if (typeof job !== 'function') return Promise.reject(new TypeError('Expected function'));
      return new Promise((resolve, reject) => {
        const record = {job, resolve, reject};
        if (active < capacity && waiting.length === 0) begin(record);
        else if (waiting.length < pendingLimit) waiting.push(record);
        else reject(new QueueFullError('Waiting bound reached'));
      });
    },
    get activeCount() { return active; },
    get pendingCount() { return waiting.length; },
  });
}
