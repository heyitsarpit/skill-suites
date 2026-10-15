import { context } from './context.mjs';
import { run } from './runner.mjs';
export function inspect(mode) {
  const c = context();
  const outer = async (c, next) => {
    c.events.push('outer:before');
    await next();
    c.events.push('outer:after');
    if (mode === 'repeat') await next();
    return 'outer';
  };
  const leaf = async (c) => {
    c.events.push('leaf');
    if (mode === 'error') throw new Error('offline');
    if (mode === 'raw') throw 'offline';
    return 'leaf';
  };
  const recover = async (c, error) => {
    c.events.push(`recover:${error.message}`);
    return 'recovered';
  };
  return run(c, [outer, leaf], recover);
}
// CONNECTION: transport registration and response sending are outside this packet.
