import { publish } from './context.mjs';
export async function run(c, handlers, recover) {
  const visited = new Set();
  async function enter(slot) {
    if (visited.has(slot)) throw new Error('repeat-next');
    visited.add(slot);
    if (slot === handlers.length) return;
    let value;
    let recovery = false;
    try {
      value = await handlers[slot](c, () => enter(slot + 1));
    } catch (error) {
      if (!(error instanceof Error) || !recover) throw error;
      c.error = error.message;
      value = await recover(c, error);
      recovery = true;
    }
    publish(c, value, recovery);
  }
  await enter(0);
  return c;
}
