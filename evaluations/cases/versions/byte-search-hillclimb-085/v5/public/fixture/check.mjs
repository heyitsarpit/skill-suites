import assert from 'node:assert/strict';
import { resolve } from 'node:path';
import { pathToFileURL } from 'node:url';
const { find } = await import(pathToFileURL(resolve(process.argv[2])).href);
const groups = [
  [[[], 0, -1], [[0], 0, 0]],
  [[[1, 2, 1], 1, 0], [[1, 2, 3], 3, 2]],
  [[[128, 255, 0], 255, 1], [[128, 255, 0], 0, 2]],
  [[[3, 4], 9, -1], [Array(4096).fill(7), 9, -1]],
  [[Array(4096).fill(7), 7, 0], [[8, 8, 9], 9, 2]],
];
for (let g = 0; g < groups.length; g++) {
  for (const [bytes, needle, expected] of groups[g]) {
    const input = Uint8Array.from(bytes);
    const copy = input.slice();
    assert.equal(find(input, needle), expected);
    assert.deepEqual(input, copy);
  }
  if (g === 4) {
    const allBytes = Uint8Array.from({ length: 512 }, (_, i) => i & 255);
    const copy = allBytes.slice();
    for (let needle = 0; needle <= 255; needle++) {
      assert.equal(find(allBytes, needle), needle);
    }
    assert.deepEqual(allBytes, copy);
  }
  console.log(`control${g + 1}: PASS`);
}
