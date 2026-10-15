export function decode(src) {
  if (!src.length) throw Error('truncated');
  const target = src[0], out = [];
  let i = 1;
  while (i < src.length) {
    const tag = src[i++];
    if (tag === 0) {
      if (i >= src.length) throw Error('truncated');
      const n = src[i++];
      if (i + n > src.length) throw Error('truncated');
      if (!n) throw Error('literal');
      if (out.length + n > target) throw Error('overflow');
      out.push(...src.slice(i, i + n)); i += n;
    } else if (tag === 1) {
      if (i + 2 > src.length) throw Error('truncated');
      const offset = src[i++], n = src[i++];
      if (!n || !offset || offset > out.length) throw Error('copy');
      if (out.length + n > target) throw Error('overflow');
      for (let j = 0; j < n; j++) out.push(out[out.length - offset]);
    } else throw Error('tag');
  }
  if (out.length !== target) throw Error('size');
  return out;
}
