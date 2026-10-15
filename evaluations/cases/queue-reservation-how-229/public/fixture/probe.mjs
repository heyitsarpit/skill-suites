import {makeSlots} from './slots.mjs';

function gate() {
  let resolve, reject;
  const promise = new Promise((yes, no) => { resolve = yes; reject = no; });
  return {promise, resolve, reject};
}

const rows = [];
function capture(label, slots, entered, outcomes = null) {
  rows.push({label, ...slots.counts(), entered: [...entered], outcomes});
}
function describe(results) {
  return results.map(result => result.status === 'fulfilled'
    ? {status: result.status, value: result.value}
    : {status: result.status, error: result.reason.message});
}

if (process.argv[2] === 'held') {
  const slots = makeSlots(1), entered = [];
  const a = gate(), b = gate(), aStarted = gate(), bStarted = gate();
  const first = slots.submit(() => {
    entered.push('A'); aStarted.resolve(); return a.promise;
  });
  capture('A submitted', slots, entered);
  const second = slots.submit(() => {
    entered.push('B'); bStarted.resolve(); return b.promise;
  });
  const done = Promise.allSettled([first, second]);
  capture('B submitted', slots, entered);
  await aStarted.promise;
  capture('A held', slots, entered);
  a.reject(new Error('missing-page'));
  await bStarted.promise;
  capture('B held after A failure', slots, entered);
  b.resolve('bravo');
  capture('all settled', slots, entered, describe(await done));
} else if (process.argv[2] === 'throw') {
  const slots = makeSlots(1), entered = [];
  const first = slots.submit(() => { entered.push('C'); throw new Error('bad-header'); });
  const second = slots.submit(() => { entered.push('D'); return 'delta'; });
  const done = Promise.allSettled([first, second]);
  capture('C and D submitted', slots, entered);
  capture('all settled', slots, entered, describe(await done));
} else {
  throw new Error('usage: node probe.mjs held|throw');
}
console.log(JSON.stringify(rows, null, 2));
