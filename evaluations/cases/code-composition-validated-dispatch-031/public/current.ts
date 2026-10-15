// Independently authored contract sketch; not an executable implementation.
export type RawEvents = {
  opened: { documentId: string; revision: number };
  closed: { documentId: string; reason: string };
};
export interface ExistingBus {
  on<K extends keyof RawEvents>(kind: K, handler: (payload: RawEvents[K]) => void): void;
  on(kind: '*', handler:
    (kind: keyof RawEvents, payload: RawEvents[keyof RawEvents]) => void): void;
  emit<K extends keyof RawEvents>(kind: K, payload: RawEvents[K]): void;
}
// ExistingBus already owns registrations, synchronous delivery and callback iteration.
// It snapshots typed registrations first, then wildcard registrations after typed delivery.
// A thrown handler stops delivery and escapes emit. No asynchronous work is supported.
