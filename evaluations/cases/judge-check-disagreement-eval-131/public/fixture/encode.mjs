export function encode(cells) {
  const slash = String.fromCharCode(92);
  const tab = String.fromCharCode(9);
  return cells.map(cell => cell.replaceAll(slash, slash + slash)
    .replaceAll(tab, slash + 't')).join(tab);
}
