export function find(bytes, needle) {
  for (let i = 0; i < bytes.length; i++) {
    if (bytes[i] === needle) return i;
  }
  return -1;
}
