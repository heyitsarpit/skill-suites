import assert from 'node:assert/strict';
import {openDesk, retireLease, replaceDeskSlot, bootArchive} from './fixture/consumers.mjs';
const lease = () => ({closed: false});
{
  const desk = openDesk(1), a = lease();
  desk.cache.add('A', a);
  assert.deepEqual(retireLease(desk, 'A', a), {status: 204, closed: true});
  assert.equal(desk.cache.has('A'), false);
  assert.deepEqual(desk.audit, [{key: 'A', resident: false, size: 0}]);
}
{
  const desk = openDesk(1), a = lease(), b = lease();
  desk.cache.add('A', a);
  assert.deepEqual(replaceDeskSlot(desk, 'B', b), {resident: 1, released: 1});
  assert.equal(a.closed, true);
  assert.equal(b.closed, false);
  assert.equal(desk.cache.has('A'), false);
  assert.equal(desk.cache.has('B'), true);
  assert.deepEqual(desk.audit, [{key: 'A', resident: false, size: 1}]);
}
{
  const desk = openDesk(2), a = lease(), b = lease(), c = lease();
  desk.cache.add('A', a); desk.cache.add('B', b);
  assert.equal(desk.cache.get('A'), a);
  desk.cache.add('C', c);
  assert.equal(desk.cache.has('A'), true);
  assert.equal(desk.cache.has('B'), false);
  assert.equal(desk.cache.has('C'), true);
  assert.equal(a.closed, false); assert.equal(b.closed, true); assert.equal(c.closed, false);
  assert.deepEqual(desk.audit, [{key: 'B', resident: false, size: 2}]);
}
{
  const a = lease(), b = lease(), c = lease(), replacement = lease();
  const desk = bootArchive([['A', a], ['B', b], ['C', c]]);
  assert.equal(desk.cache.size, 3);
  desk.cache.remove('missing'); desk.cache.add('B', replacement);
  assert.equal(desk.cache.size, 3);
  for (const key of ['A', 'B', 'C']) assert.equal(desk.cache.has(key), true);
  assert.equal(desk.cache.get('B'), replacement);
  assert.deepEqual(desk.audit, []);
  for (const item of [a, b, c, replacement]) assert.equal(item.closed, false);
}
console.log('baseline consumer boundary vectors satisfied');
