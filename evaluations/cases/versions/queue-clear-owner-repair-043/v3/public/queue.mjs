// Independently authored queue fixture. No upstream code is redistributed.
export function makeQueue({rejectWaiting = false} = {}) {
  let active = false;
  const waiting = [];
  function pump() {
    if (active || waiting.length === 0) return;
    active = true;
    const item = waiting.shift();
    Promise.resolve().then(item.work).then(item.resolve, item.reject).finally(() => {
      active = false;
      pump();
    });
  }
  return {
    submit(work) {
      return new Promise((resolve, reject) => {
        waiting.push({work, resolve, reject});
        pump();
      });
    },
    clear() { waiting.length = 0; },
    counts() { return {active: Number(active), waiting: waiting.length}; }
  };
}

// Related path: separately owned by thumbnail service; not authorized for repair.
export function clearThumbnailBacklog(backlog) { backlog.splice(0); }

// Related path: retries retain records; callers receive a terminal rejection.
export function rejectRetries(records) {
  for (const record of records.splice(0)) record.reject(new Error('RetryStopped'));
}
