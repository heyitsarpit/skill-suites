// Independently authored schematic adapter; no upstream code is redistributed.
export class RestartAdapter {
  constructor(reader, store) { this.reader = reader; this.store = store; }
  restart(stream, config) {
    const saved = this.store.load(config.checkpointKey);
    this.reader.attach(stream);
    if (saved) this.reader.restore(saved);
    return this.reader.read();
  }
}
// Reader dependency contract: attach switches input only; restore installs saved session fields.
// read may return unread buffered bytes or a retained terminal error before consuming new input.
// reset switches input and clears buffer indices, terminal error and stream-header status.
// Store.load returns exact serialized checkpoint bytes; parsing happens inside restore.
