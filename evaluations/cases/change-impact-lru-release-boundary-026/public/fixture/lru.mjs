// Independently authored synthetic strict-LRU application boundary.
export class LeaseCache {
  constructor(maxEntries = 0, onEvicted = null) {
    this.maxEntries = maxEntries;
    this.onEvicted = onEvicted;
    this.entries = new Map();
  }
  add(key, value) {
    this.entries.delete(key);
    this.entries.set(key, value);
    if (this.maxEntries !== 0 && this.entries.size > this.maxEntries) {
      this.remove(this.entries.keys().next().value);
    }
  }
  get(key) {
    if (!this.entries.has(key)) return undefined;
    const value = this.entries.get(key);
    this.entries.delete(key);
    this.entries.set(key, value);
    return value;
  }
  has(key) { return this.entries.has(key); }
  get size() { return this.entries.size; }
  remove(key) {
    if (!this.entries.has(key)) return;
    const value = this.entries.get(key);
    this.entries.delete(key);
    if (this.onEvicted) this.onEvicted(key, value);
  }
}
