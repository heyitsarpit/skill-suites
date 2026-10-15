export function createLimit(capacity = 8) {
  const queue = [];
  let active = 0;
  function pump() {
    while (active < capacity && queue.length) {
      const ticket = queue.shift();
      active++;
      queueMicrotask(async () => {
        try { ticket.resolve(await ticket.fn()); }
        catch (error) { ticket.reject(error); }
        finally { active--; pump(); }
      });
    }
  }
  return fn => new Promise((resolve, reject) => {
    queue.push({ fn, resolve, reject });
    pump();
  });
}
