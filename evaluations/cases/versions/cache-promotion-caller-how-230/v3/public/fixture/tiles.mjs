export function tileStore(width) {
  let recent = [];
  let older = [];
  const dropped = [];
  function locate(rows, key) { return rows.findIndex(row => row[0] === key); }
  function insert(key, value) {
    recent.push([key, value]);
    if (recent.length === width) {
      dropped.push(...older.map(row => row[0]));
      older = recent;
      recent = [];
    }
  }
  return {
    write(key, value) {
      const at = locate(recent, key);
      if (at >= 0) recent[at] = [key, value];
      else insert(key, value);
    },
    read(key) {
      const live = locate(recent, key);
      if (live >= 0) return recent[live][1];
      const stale = locate(older, key);
      if (stale < 0) return null;
      const [row] = older.splice(stale, 1);
      insert(row[0], row[1]);
      return row[1];
    },
    inspect() {
      return {
        recent: recent.map(row => [...row]), older: older.map(row => [...row]),
        dropped: [...dropped],
      };
    },
  };
}
