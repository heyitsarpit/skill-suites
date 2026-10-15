// Independently authored binary-marker reader fixture; not upstream memchr code.
export function* markerOffsets(haystack, needle) {
  if (!(haystack instanceof Uint8Array) || !(needle instanceof Uint8Array)) {
    throw new TypeError('byte arrays required');
  }
  let cursor = 0;
  while (cursor <= haystack.length) {
    let found = -1;
    for (let start = cursor; start + needle.length <= haystack.length; start++) {
      let equal = true;
      for (let j = 0; j < needle.length; j++) {
        if (haystack[start + j] !== needle[j]) { equal = false; break; }
      }
      if (equal) { found = start; break; }
    }
    if (found < 0) return;
    yield found;
    cursor = found + 1;
  }
}
