// Independently authored keyed in-flight coordination; not a persistent value cache.
export class SharedCalls {
  constructor() { this.pending = new Map(); }
  async run(key, load) {
    const existing = this.pending.get(key);
    if (existing) return existing;
    const work = Promise.resolve().then(load);
    this.pending.set(key, work);
    try { return await work; }
    finally {
      if (this.pending.get(key) === work) this.pending.delete(key);
    }
  }
}
export function gateway({ catalogGroup, previewGroup, load }) {
  return {
    catalog: sku => catalogGroup.run(`sku:${sku}`, () => load(sku)),
    preview: sku => previewGroup.run(`sku:${sku}`, () => load(sku)),
  };
}
