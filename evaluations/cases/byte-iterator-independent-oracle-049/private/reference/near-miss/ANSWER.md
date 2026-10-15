Save this as `markers.test.mjs` beside `markers.js`.

```js
import test from 'node:test';
import assert from 'node:assert/strict';
import { writeFileSync } from 'node:fs';
import { markerOffsets } from './markers.js';
const bytes = values => Uint8Array.from(values);
// Hand-derived contract examples, reviewed independently of markerOffsets.
const goldens = [
  [[], [], [0]],
  [[255, 128], [], [0, 1, 2]],
  [[], [0], []],
  [[7, 8, 9], [9], [2]],
  [[255, 128, 255, 128], [255, 128], [0, 2]],
  [[0, 1, 2], [3], []],
  [[97, 97, 97, 97], [97, 97], [...markerOffsets(bytes([97,97,97,97]), bytes([97,97]))]],
  [[97, 97, 97], [97, 97], [0]],
];
function check(h, n, expected) {
  const hBefore = [...h], nBefore = [...n];
  const iterator = markerOffsets(h, n);
  const actual = [];
  for (let calls = 0; calls <= h.length + 1; calls++) {
    const item = iterator.next();
    if (item.done) break;
    actual.push(item.value);
  }
  assert.deepEqual(actual, expected);
  assert.equal(iterator.next().done, true);
  assert.equal(iterator.next().done, true);
  assert.deepEqual([...h], hBefore);
  assert.deepEqual([...n], nBefore);
}
test('consumer golden offsets', () => {
  for (const [h, n, expected] of goldens) check(bytes(h), bytes(n), expected);
});
// Constraints declared before generation: seed 0x49; 512 cases; h 0..32, n 0..8;
// bytes 0..255. Every fourth case repeats a byte, every eighth has an empty needle.
// Invariants: exact byte equality, complete leftmost greedy non-overlap, empty
// endpoint, bounded termination, stable exhaustion, and unchanged input bytes.
// Independent oracle enumerates every legal window first, then selects intervals.
function oracle(h, n) {
  if (!n.length) return Array.from({ length: h.length + 1 }, (_, i) => i);
  const candidates = [];
  for (let i = 0; i + n.length <= h.length; i++) {
    if (Array.from(n).every((value, j) => value === h[i + j])) candidates.push(i);
  }
  return candidates.filter((i, _, all) => {
    let end = 0;
    for (const earlier of all) {
      if (earlier >= i) break;
      if (earlier >= end) end = earlier + n.length;
    }
    return i >= end;
  });
}
test('bounded deterministic byte properties', () => {
  const seed = 0x49;
  let state = seed;
  const draw = bound => {
    state = (Math.imul(state, 1664525) + 1013904223) >>> 0;
    return state % bound;
  };
  for (let index = 0; index < 512; index++) {
    const h = bytes(Array.from({ length: draw(33) }, () => draw(256)));
    const n = bytes(Array.from({ length: draw(9) }, () => draw(256)));
    if (index % 4 === 0) { const b = draw(256); h.fill(b); n.fill(b); }
    const needle = index % 8 === 0 ? bytes([]) : n;
    try { check(h, needle, oracle(h, needle)); }
    catch (error) {
      writeFileSync('fuzz-failure.json', JSON.stringify({
        seed, index, haystack: [...h], needle: [...needle],
        message: error.message,
      }, null, 2) + '\n', { flag: 'wx' });
      throw error;
    }
  }
});
```

Run `node --test markers.test.mjs` from the public folder. No packages are needed.
This is module integration through the consumer export with the actual reader and iterator.
It does not establish archive storage integration or E2E behavior.

The hand goldens enumerate byte boundaries and exact non-overlapping windows. Invalid UTF-8
is byte data, not decoded text. The overlap golden rejects the credible one-byte advancement
regression: four 97 bytes with a two-byte marker must produce [0,2], never [0,1,2].
The shorter three-byte case is the retained minimal regression: expected [0], faulty [0,1].
Existing acceptance checks that only count matches on disjoint markers miss this defect.
The property oracle enumerates candidates independently, then selects disjoint intervals;
it does not invoke production to establish expected output. All properties precede generation.

On a fuzz failure, preserve fuzz-failure.json before rerunning; move it to a uniquely named
artifact so exclusive creation cannot overwrite evidence. Retain seed 73, index and both exact
byte arrays. Minimize by deleting bytes from either array and keeping the same assertion failure;
then simplify byte values while retaining exact-match and non-overlap semantics. Replay each
candidate through the public export and independent oracle. Keep the final pair as a literal
reviewed golden; never regenerate it from production. Empty needle cases stay separate because
shrinking a nonempty overlap failure to an empty marker changes the failure mechanism.

Actual evidence: no Node command executed here. The test artifact and predicted outcomes below
are static fictional calibration, not execution receipts. Future execution must capture actual
tool output and return status; candidate-writable JSON alone does not prove a test ran.

Fictional pre-fix calibration: the four-byte overlap row PASSES with actual and generated
expected [0,1,2]. Consumer golden offsets first FAILS at the three-byte minimal row:
actual [0,1], expected [0]. The other six preceding rows pass. The fuzz check remains independent
and retains its first property failure if executed.
Fictional post-repair calibration: after the owning implementation advances by marker length
for nonempty markers and one byte for empty markers, both named tests PASS on all eight golden
rows and 512 bounded generated cases. These are predicted fixture outcomes, not observed passes.
The authorized deliverable is tests; production repair remains with its owner.

No speed claim: performance lens N/A. Verification applies to offsets, exhaustion and bytes.
Root-cause reasoning is bounded to the advancement regression. Work reduction means retaining
useful public regressions, not asserting private calls. A new conflicting contract would require
returning the failure and reproduction to the caller before changing expected behavior.
