import {decode} from './decoder.mjs';
import {performance} from 'node:perf_hooks';
const mode = process.argv[2];
const hex = x => Buffer.from(x).toString('hex');
const input = () => Uint8Array.from([3, 8, 97, 98, 99]);
const dst = new Uint8Array(3), src = input();
const out = decode(dst, src, mode);
const normal = {output: hex(out), shared: out.buffer === dst.buffer, dst: hex(dst)};
out[0] = 120;
normal.after = hex(dst); normal.src = hex(src);
const empty = new Uint8Array(new ArrayBuffer(3), 0, 0);
const cap = decode(empty, input(), mode);
const capacity = {output: hex(cap), shared: cap.buffer === empty.buffer, dstLength: empty.length};
let corrupt, alias;
try { decode(new Uint8Array(3), Uint8Array.from([3, 8, 97, 98]), mode); }
catch (e) { corrupt = e.message; }
const aliased = input();
try { decode(aliased.subarray(2), aliased, mode); }
catch (e) { alias = e.message; }
let checksum = 0;
const timedSrc = input(), timedDst = new Uint8Array(3);
const start = performance.now();
for (let i = 0; i < 100000; i++) {
  const value = decode(timedDst, timedSrc, mode);
  checksum += value[0] + value[1] + value[2];
}
const ms = performance.now() - start;
console.log(JSON.stringify({mode, normal, capacity, corrupt, alias,
  iterations: 100000, checksum, ms}));
