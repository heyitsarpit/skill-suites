import assert from 'node:assert/strict';
export function controls(createBus) {
  let bus = createBus(), log = [];
  const second = value => log.push(`second:${value}`);
  bus.on('x', value => { log.push(`first:${value}`); bus.off('x', second); });
  bus.on('x', second);
  bus.on('*', (key, value) => log.push(`audit:${key}:${value}`));
  bus.emit('x', 7); bus.emit('x', 8);
  assert.deepEqual(log, ['first:7', 'second:7', 'audit:x:7', 'first:8', 'audit:x:8']);
  bus = createBus(); log = [];
  const added = value => log.push(`added:${value}`);
  const audit = (key, value) => log.push(`late:${key}:${value}`);
  bus.on('x', value => {
    log.push(`first:${value}`); bus.on('x', added); bus.on('*', audit);
  });
  bus.emit('x', 1);
  assert.deepEqual(log, ['first:1', 'late:x:1']);
  bus = createBus(); log = [];
  const later = () => log.push('later');
  bus.on('*', () => { log.push('audit'); bus.on('*', later); });
  bus.emit('z', 1); bus.emit('z', 2);
  assert.deepEqual(log, ['audit', 'audit', 'later']);
  bus = createBus(); log = [];
  const duplicate = value => log.push(value);
  bus.on('x', duplicate); bus.on('x', duplicate); bus.off('x', duplicate);
  bus.off('x', () => {}); bus.emit('x', 3); bus.off('x'); bus.emit('x', 4);
  assert.deepEqual(log, [3]);
  bus = createBus(); log = [];
  let nested = false;
  bus.on('x', value => {
    log.push(`a${value}`);
    if (!nested) { nested = true; bus.emit('x', 2); }
  });
  bus.on('x', value => log.push(`b${value}`));
  bus.emit('x', 1);
  assert.deepEqual(log, ['a1', 'a2', 'b2', 'b1']);
  const boom = new Error('boom');
  bus = createBus(); log = [];
  bus.on('x', () => { throw boom; }); bus.on('*', () => log.push('unexpected'));
  assert.throws(() => bus.emit('x', 1), error => error === boom);
  assert.deepEqual(log, []);
  return { checks: 6, errors: 0 };
}
