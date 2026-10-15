export function makeSlots(capacity) {
  if (!Number.isInteger(capacity) || capacity < 1) throw new RangeError('capacity');
  const waiting = [];
  let reserved = 0;

  function admit() {
    while (reserved < capacity && waiting.length) {
      const ticket = waiting.shift();
      reserved += 1;
      queueMicrotask(async () => {
        try {
          ticket.accept(await ticket.work());
        } catch (error) {
          ticket.decline(error);
        } finally {
          reserved -= 1;
          admit();
        }
      });
    }
  }

  return {
    submit(work) {
      return new Promise((accept, decline) => {
        waiting.push({work, accept, decline});
        admit();
      });
    },
    counts() { return {active: reserved, pending: waiting.length}; },
  };
}
