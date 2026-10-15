import {makeQueue} from './queue.mjs';
// Ten microtask turns bound each checkpoint. Never await abandoned promises.
const tick = async () => { for (let i = 0; i < 10; i++) await Promise.resolve(); };
const gate = () => {
  let resolve, reject;
  const promise = new Promise((a, b) => { resolve = a; reject = b; });
  return {promise, resolve, reject};
};
export async function drive(spec) {
  const queue = makeQueue(spec.rejectOnClear), a = gate(), d = gate();
  const states = {}, invoked = [], rows = [];
  const add = (id, fn) => {
    states[id] = 'pending';
    queue.add(() => { invoked.push(id); return fn(); }).then(
      () => { states[id] = 'fulfilled'; },
      e => { states[id] = e.name === 'AbortError' ? 'aborted' : 'rejected'; }
    );
  };
  const snap = label => rows.push({label, ...queue.counts(), invoked: [...invoked],
    states: {...states}});
  add('A', () => a.promise); add('B', () => 'b'); add('C', () => 'c');
  await tick(); snap('held');
  queue.clear(); await tick(); snap('cleared');
  add('D', () => d.promise); await tick(); snap('new-waiter');
  if (spec.failA) a.reject(new Error('task-failed')); else a.resolve('a');
  await tick(); snap('released-A');
  d.resolve('d'); await tick(); snap('finished');
  return {id: spec.id, rows};
}
