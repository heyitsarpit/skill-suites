// Narrow S1 literal-block adaptation; not a full Snappy decoder.
export function decode(dst, src, mode) {
  if (!['reuse', 'fresh'].includes(mode)) throw Error('MODE');
  const overlap = dst.buffer === src.buffer &&
    dst.byteOffset < src.byteOffset + src.length &&
    src.byteOffset < dst.byteOffset + dst.length;
  if (overlap) throw Error('OVERLAP');
  if (src.length < 2 || src[0] > 60 || src[1] !== ((src[0] - 1) << 2) ||
      src.length !== src[0] + 2) throw Error('CORRUPT');
  const out = mode === 'reuse' && dst.length >= src[0]
    ? dst.subarray(0, src[0]) : new Uint8Array(src[0]);
  out.set(src.subarray(2));
  return out;
}
