# Compose the document-preview cache

Propose a bounded design for the preview cache used by the attached two caller sketches.
The raw storage API makes callers repeat expiry decisions and removal-notice knowledge.
We want one usable cache boundary that owns these facts. Keep caller fallback policy visible.

The sketches and the following example are hypothetical, independently authored design inputs.
At time 80, key `guide` has deadline 80. The interactive path treats it as expired; the export
path returns its preview. This is a supplied thought experiment, not an executed incident trace.

## Agreed behavior

- Keys are nonempty strings. Preview values are immutable `{ html: string }` snapshots.
  Inputs are already validated at the application entry; no additional HTML sanitization is needed.
- Calls are synchronous and sequential. A borrowed total clock returns finite, nonnegative,
  nondecreasing integer milliseconds. TTL is fixed at 80 milliseconds. Deadline arithmetic must
  be safe: reject a put with a domain deadline error before mutation if `now + 80` is unsafe.
- Capacity is two entries. Replacing a present key refreshes its deadline without a removal notice.
  A new key at capacity is rejected before mutation. Expired entries still occupy slots until
  lookup or explicit removal of that key; put does not sweep or evict other keys.
- A lookup observes time once. Deadline `<= observed time` is expired. A hit guarantees freshness
  only at that observation point; callers never inspect deadlines or delete raw entries.
- Explicit removal and expiry removal emit the same authoritative notice with key, preview,
  and reason (`explicit` or `expired`). The notice means removal is already committed.
  Absent-key removal emits nothing. A notice cannot be emitted for an uncommitted removal.
- Reporting uses a borrowed synchronous sink which may throw any value. Removal remains committed
  if reporting fails. The cache returns a domain reporting failure retaining the original cause
  and the removal notice. Raw sink failures must not escape the cache boundary. No automatic retry,
  fallback, undo, durable log, or claim of exactly-once external delivery is required.
- Both callers receive a meaningful hit/miss or domain failure through the cache boundary.
  The interactive caller falls back to `renderLocal(key)` on a miss; the export caller uses
  `placeholder(key)` on a miss. Both supplied fallback functions are total for valid keys.
  On reporting failure each caller returns its own diagnostic
  outcome; it must not silently reinterpret that failure as a miss or retry the removal.

## Return

Give concerns and boundaries, authoritative protocols with their established facts, and operation
contracts (input, return, failure, dependencies) for parts and the cache composite. Show a concrete
flow and caller code shape for both consumers. State ownership, lifetime, hidden knowledge,
verification targets, and remaining ambiguity. Explain reuse and reader effort without claiming
measured speed. A function or class layout is your choice; concrete sketches must support the
proposed contracts. Preserve shared protocol meaning across levels.

Stop at the design response. No full implementation, patch, Spec/index artifact, test execution,
source research, benchmark, or repository changes are requested. Background expiry, concurrency,
reentrant callbacks, timers, distributed invalidation, resize, and durable delivery are excluded.
