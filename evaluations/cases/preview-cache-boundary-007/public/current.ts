// Design sketches: intentionally incomplete; not an executable package.
type Preview = Readonly<{ html: string }>;
type Entry = { preview: Preview; deadline: number };
interface RawStore {
  entries: Map<string, Entry>;
}
interface Sink { write(message: string): void }
declare function renderLocal(key: string): Preview;
declare function placeholder(key: string): Preview;

function interactive(key: string, store: RawStore, now: number, sink: Sink): Preview {
  const entry = store.entries.get(key);
  if (!entry) return renderLocal(key);
  if (entry.deadline <= now) {
    store.entries.delete(key);
    sink.write(`removed:${key}:expired:${entry.preview.html}`);
    return renderLocal(key);
  }
  return entry.preview;
}

function exportPreview(key: string, store: RawStore, sink: Sink): Preview {
  const entry = store.entries.get(key);
  if (!entry) return placeholder(key);
  // The duplicated notice spelling exists here, but freshness is not checked.
  const remove = () => {
    store.entries.delete(key);
    sink.write(`removed:${key}:explicit:${entry.preview.html}`);
  };
  void remove;
  return entry.preview;
}
