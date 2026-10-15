# Preview cache composition

Keep one PreviewCache capability as the owner of entries, deadlines, and committed removals.
Reuse the existing application's Preview type and caller fallback functions. Replace RawStore's
public map surface; extending it with public expiry helpers would leave ownership in consumers.
No pass-through manager is needed. Notice formatting is a stateless transformer, not a state owner.

## Protocols and facts

```ts
type Preview = Readonly<{ html: string }>;
type Key = string; // nonempty, established at the existing application entry
// These definitions are shared, not repeated for caller and reporter levels.
type RemovalNotice = Readonly<{
  key: Key; preview: Preview; reason: 'explicit' | 'expired';
}>; // only the cache constructs this after deletion has committed
type Lookup = { kind: 'hit'; preview: Preview; observedAt: number } | { kind: 'miss' };
type CacheFailure =
  | { kind: 'capacity' }
  | { kind: 'deadline' }
  | { kind: 'reporting'; notice: RemovalNotice; cause: unknown };
type Result<T> = { ok: true; value: T } | { ok: false; error: CacheFailure };
```

A hit establishes `stored deadline > observedAt` at the named clock observation only. It makes
no promise about freshness later. Miss means absent or committed expiry removal with successful
reporting. Reporting failure is a separate outcome, never a disguised miss. Preview content is
immutable; a hit is a snapshot, not a live entry handle. RemovalNotice carries committed removal,
not successful delivery. Keep deadlines and mutable Entry values private; do not return primitives
that make a consumer reconstruct freshness. Clock validation is the supplier's agreed contract;
checked addition inside the cache enforces safe deadlines.

## Contracts and composition levels

| Boundary / operation | Input | Return | Failure | Dependencies |
|---|---|---|---|---|
| Clock.now | none | agreed timestamp | none | borrowed clock capability |
| formatNotice | RemovalNotice | notice string | none for valid notice | none |
| Sink.write | string | void | arbitrary thrown cause | borrowed sink capability |
| reportRemoval | RemovalNotice | Result<void> | reporting with notice/cause | Sink, formatter |
| Cache.put | Key, Preview | Result<void> | capacity or deadline | private entries, Clock |
| Cache.lookup | Key | Result<Lookup> | reporting | private entries, Clock, reporter |
| Cache.remove | Key | Result<boolean> | reporting | private entries, reporter |

Result's failure variants narrow per operation as shown; invalid raw input is outside these
validated contracts. Private entries store `{preview, deadline}` in a single map. Cache construction
accepts Clock and Sink; it supplies formatting/reporting internally. Consumers require only the
constructed cache. Cache owns its map for its lifetime; it borrows clock/sink and neither closes
nor replaces them. There are no background resources. The reporter has no retry queue or mutable
state. Internally deletion publishes one removal decision before any sink effect.

```ts
function reportRemoval(notice: RemovalNotice): Result<void> {
  try { sink.write(formatNotice(notice)); return { ok: true, value: undefined }; }
  catch (cause) { return { ok: false, error: { kind: 'reporting', notice, cause } }; }
}
// Cache.lookup shape:
const observedAt = clock.now();
const entry = entries.get(key);
if (!entry) return success({ kind: 'miss' });
if (entry.deadline > observedAt)
  return success({ kind: 'hit', preview: entry.preview, observedAt });
entries.delete(key);
const notice: RemovalNotice = { key, preview: entry.preview, reason: 'expired' };
const reported = reportRemoval(notice);
return reported.ok ? success({ kind: 'miss' }) : reported;
```

The sketches use success as a Result constructor; the narrowed reporting failure is valid for
lookup. Explicit remove uses the same deletion/notice/report sequence with reason explicit and
returns true on successful reporting; absent returns false without consulting the sink.
Put samples time once and checks safe addition before any mutation. For a new key it also checks
size < 2. Rejection leaves the map unchanged. Present-key replacement sets a new immutable preview
and deadline without a notice. Put never sweeps expired entries, and get never promotes entries.
These state rules belong to the cache owner, not formatter or callers.

## Flow and callers

```text
Key → Cache.lookup → clock observation → private entry decision
  fresh → Hit(snapshot, observation) → caller presentation
  absent → Miss → caller fallback
  expired → delete → RemovalNotice → format → sink
    sink accepted → Miss → caller fallback
    sink threw → ReportingFailure(notice, cause) → caller diagnostic
```

```ts
function interactive(key: Key, cache: PreviewCache) {
  const result = cache.lookup(key);
  if (!result.ok) return { kind: 'interactive-diagnostic', error: result.error };
  return { kind: 'preview', preview: result.value.kind === 'hit'
    ? result.value.preview : renderLocal(key) };
}
function exportPreview(key: Key, cache: PreviewCache) {
  const result = cache.lookup(key);
  if (!result.ok) return { kind: 'export-diagnostic', error: result.error };
  return { kind: 'preview', preview: result.value.kind === 'hit'
    ? result.value.preview : placeholder(key) };
}
```

Each caller takes Key and PreviewCache plus its existing fallback capability, returns preview or
its named diagnostic, and has no additional failures for the agreed total fallback functions.
Neither caller catches raw sink failures or retries removal.
The cache exposes every internal obligation consumers need: domain failures retain diagnostic
causes and committed notices. Neither consumer needs reporter contracts to use the cache.

## Boundary review and verification targets

The cache hides one coherent capability; implementation replacement preserves the public results.
It centralizes deadline comparison, mutation authority, and removal construction. The formatter
hides notice spelling in one place. Caller ordering/branching remains visible. Shared notice and
Preview meaning survive every level. There is one mutable map to remember and no synchronized
caller freshness flags. Readers trace cache → reporter → sink only for reporting; a wrapper would
add a layer without policy. This removes repeated knowledge, not a measured latency claim.

Propose checks through PreviewCache and the two consumers using a controlled clock and sink ledger.
Put guide at 0: lookup at 79 yields hit; at 80 yields miss plus one committed expiry notice.
Both consumers at 80 select their distinct fallbacks. A throwing sink yields reporting cause and
notice; the next lookup misses without another notice, proving removal remained committed.
Absent remove reports false with no sink call. Explicit removal reports true and explicit reason.
Replacement at 50 yields hit at 129 and expiry at 130. Full capacity rejects a third key without
notice or mutation, including when another key is expired but unobserved. Unsafe deadline put
rejects before mutation. Observe sink outcomes without pretending a throw proves no partial write.
These are design targets, not executed evidence. No unresolved ownership remains in this scope.
