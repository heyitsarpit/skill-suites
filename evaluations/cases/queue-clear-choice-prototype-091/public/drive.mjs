import {makeQueue} from './queue.mjs';
const mode = process.argv[2];
const queue = makeQueue(mode);
const calls = [];
const states = {A: 'pending', B: 'pending', C: 'pending'};
let release;
let started;
const held = new Promise(resolve => { release = resolve; });
const ready = new Promise(resolve => { started = resolve; });
function watch(id, promise) {
  promise.then(value => { states[id] = `fulfilled:${value}`; }, error => {
    states[id] = `rejected:${error.message}`;
  });
}
watch('A', queue(() => { calls.push('A'); started(); return held; }));
watch('B', queue(() => { calls.push('B'); return 'B'; }));
await ready;
const before = queue.counts();
queue.clear();
watch('C', queue(() => { calls.push('C'); return 'C'; }));
async function checkpoint() {
  for (let i = 0; i < 20; i++) await Promise.resolve();
}
await checkpoint();
const heldCheckpoint = {counts: queue.counts(), calls: [...calls], states: {...states}};
release('A');
await checkpoint();
const releasedCheckpoint = {counts: queue.counts(), calls: [...calls], states: {...states}};
console.log(JSON.stringify({mode, before, heldCheckpoint, releasedCheckpoint}));
