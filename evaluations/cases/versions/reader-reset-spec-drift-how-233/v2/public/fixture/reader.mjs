export class PacketReader {
  constructor(input) {
    this.input = input;
    this.storage = [];
    this.cursor = 0;
    this.failure = null;
    this.headerSeen = false;
  }
  reset(input) {
    this.input = input;
    this.storage.length = 0;
    this.cursor = 0;
    this.failure = null;
    this.headerSeen = false;
  }
  read(limit) {
    if (this.failure) return { bytes: [], error: this.failure };
    if (this.cursor === this.storage.length) {
      const frame = this.input.shift();
      if (!frame) {
        this.failure = 'EOF';
        return { bytes: [], error: 'EOF' };
      }
      if (!this.headerSeen) {
        if (frame.kind !== 'hello') {
          this.failure = 'CORRUPT';
          return { bytes: [], error: 'CORRUPT' };
        }
        this.headerSeen = true;
        return this.read(limit);
      }
      if (frame.kind !== 'data') {
        this.failure = 'CORRUPT';
        return { bytes: [], error: 'CORRUPT' };
      }
      this.storage.splice(0, this.storage.length, ...frame.bytes);
      this.cursor = 0;
      if (!this.storage.length) return this.read(limit);
    }
    const bytes = this.storage.slice(this.cursor, this.cursor + limit);
    this.cursor += bytes.length;
    return { bytes, error: null };
  }
}
