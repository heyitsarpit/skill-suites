export function decode(src) {
  const bad = () => { throw Error('corrupt'); };
  if (!src.length || src[0] > 127) bad();
  const out = new Uint8Array(src[0]);
  let s = 1;
  let d = 0;
  while (s < src.length) {
    const tag = src[s++];
    const kind = tag & 3;
    const length = (tag >> 2) + 1;
    if (kind === 0) {
      if (length > 60 || s + length > src.length || d + length > out.length) bad();
      for (let i = 0; i < length; i++) out[d++] = src[s++];
    } else if (kind === 2) {
      if (s + 2 > src.length) bad();
      const offset = src[s++] | (src[s++] << 8);
      if (offset <= 0 || offset > d || d + length > out.length) bad();
      for (let i = 0; i < length; i++, d++) out[d] = out[d - offset];
    } else bad();
  }
  if (d !== out.length) bad();
  return out;
}
