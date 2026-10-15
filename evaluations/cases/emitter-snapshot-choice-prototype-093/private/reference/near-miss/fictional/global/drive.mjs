import { emitter } from './emitter.mjs';
const mode = process.argv[2];
const traces = {};
for (const scenario of ['add', 'remove', 'typed', 'wild', 'throw']) {
  const e = emitter(mode), trace = [];
  const old = (type, value) => trace.push(`old:${type}:${value}`);
  const late = (type, value) => trace.push(`late:${type}:${value}`);
  const second = value => trace.push(`second:${value}`);
  let first = true;
  e.on('x', value => {
    trace.push(`typed:${value}`);
    if (scenario === 'throw') throw new Error('STOP');
    if (!first) return;
    first = false;
    if (scenario === 'add') e.on('*', late);
    if (scenario === 'remove') e.off('*', old);
    if (scenario === 'typed') e.off('x', second);
  });
  if (scenario === 'typed') e.on('x', second);
  if (scenario === 'wild') e.on('*', (type, value) => {
    trace.push(`mutator:${type}:${value}`); e.off('*', old);
  });
  e.on('*', old);
  for (const value of [1, 2]) {
    try { e.emit('x', value); } catch (error) { trace.push(`error:${error.message}`); }
  }
  traces[scenario] = trace;
}
console.log(JSON.stringify({ mode, traces }));
