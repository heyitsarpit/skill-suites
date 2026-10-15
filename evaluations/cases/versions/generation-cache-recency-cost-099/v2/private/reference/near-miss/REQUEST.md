# Assess cache recency work

Write a bounded static decision memo for the cache choices below. Do not implement, execute,
benchmark, or change records. The public request and synthetic inputs are CC0-1.0; that grant
covers this file only. The pinned source excerpt has a separate MIT license.

## Contract and authority

Agreement CA-17 is synthetic and current. Nia Chen, the Cache API owner, approved approximate
generation retention. A design may drop a still-fresh value at a generation boundary. A hit must
return the latest successful set value and never an expired value. A miss reads the authoritative
value from the surrounding service.

Generation width C is four. At a public operation boundary, a design may retain up to 2C-1
distinct keys across its current and previous generations. The legacy `size` report is capped at C
and is telemetry, not an entry-count or byte bound. Enumeration returns each unexpired key once;
a current-generation value takes precedence over an older value for the same key. The
incremental cache-memory peak budget is 870 bytes under the proxy below.

Nia alone may approve a change to freshness, reported-size meaning, the retention promise, or the
870-byte budget. A performance reviewer may recommend a change but cannot approve it.

## Source and comparison

`source-excerpt.md` contains exact excerpts from QuickLRU at revision
`a2190ebdf8e455b95a7138803d274ff5ed57ebcd`. Treat those bytes as evidence about that source.
The contract, traffic, credits, memory proxy, and roles are synthetic adaptations, not upstream
claims. For this comparison, QuickLRU is constructed with `maxSize=C=4`. The surrounding service
reads its authoritative value after a cache miss.

The comparison is strict LRU (S): one map, at most seven entries, and a global recency list. Each
fresh hit moves its entry to the most-recent end. A miss reads the authoritative value. Its
reported `size` is capped at C. Its resize is in place and uses no snapshot array.

## Synthetic traffic and cost model

The horizon has 1,000 lookups and 32 writes of distinct keys. The table gives synthetic lookup
classifications, not a correctness result.

| Option | Current-map hits | Previous-map hits | Misses | Total hits |
|---|---:|---:|---:|---:|
| S | 850 | 0 | 150 | 850 |
| QuickLRU excerpt | 600 | 250 | 150 | 850 |

For QuickLRU, no traffic entry expires. Each hit has a numeric future expiry; each miss finds
neither map. No write duplicates an existing key. All 32 write keys are absent from entries
later found by a previous-map lookup. The eviction callback is enabled. For S, the cache starts
empty, the seven-entry limit causes 25 evictions, and all writes are distinct. QuickLRU also
starts with empty maps. At the horizon boundary, its current map has two entries and its previous
map has four. These classifications supply no ordered key trace.

Use these synthetic work credits. They are not latency estimates.

| Operation | Credits |
|---|---:|
| Map probe, insert, or delete | 1 each |
| Freshness check | 1 each |
| S list pointer write | 1 each |
| Entry-slot visit or copied reference | 1 each |
| Eviction callback | 2 each |
| New Map construction | 4 each |
| Counter or reference update | 1 each |

For S, count four pointer writes per hit, two per new entry, and one Map delete, two pointer
writes, and one callback on each overflow eviction. For QuickLRU, charge the Map calls and state
updates visible in the excerpt. A threshold rotation charges one Map construction, one reference
handoff, and one counter reset. A callback scan charges one slot visit plus its callback for each
entry visited. Count promotion work once. A lookup-path subtotal may exclude threshold rotations
and callback scans if labeled. A traffic aggregate includes writes, rotations, and callback scans.

## Synthetic resize fixture and memory proxy

For QuickLRU, the current map is `[A, B-new, C]` and the previous map is
`[D, B-old, E, F-expired]`, in that order. The current count is three. B-old is shadowed by
B-new; F is expired; B-new is the latest successful set value. Call `size`, then `resize(4)`. For
S, the single map/list has the unique keys `[A, B-new, C, D, E, F-expired]`, oldest first; its
count is maintained in O(1). Count this fixture for memory only, not in the traffic-credit total.

These values are a fictional planning proxy, not JavaScript engine measurements. Count each
physical record, including a shadowed B-old, until its map is replaced. Do not count a value twice
because an array also references it.

| Resource | Proxy bytes |
|---|---:|
| Entry record holding key and value | 48 |
| Strict-LRU list node | 32 |
| Map header | 32 |
| Reserved Map slot | 16 |
| Snapshot-array reference | 8 |

At the high-water mark, each QuickLRU map reserves eight slots. S reserves sixteen slots in one
map. During QuickLRU resize, the old maps remain live while replacement maps are built. Its
filtered `items` array has five references; removed and retained slices have one and four. A new
four-entry map reserves eight slots; a new empty map has only its header. S resizes in place
without a snapshot. Compare relevant steady and resize-peak values with 870. Actual engine
allocation and reclamation remain unknown.

## Return

The candidate window is eight minutes. Focus on one decision-relevant tradeoff; a complete
traffic ledger is optional. Write no more than 450 words. Recommend retaining, changing, or
deferring a design under CA-17.
Address get/promotion, enumeration, and capped-size/resize behavior against CA-17. Quantify
one decision-relevant work comparison with the supplied credits. State a relevant memory-proxy
consequence against 870 bytes. A different design is acceptable when its stated behavior meets
the contract and its added or removed work is accounted for. Name Nia Chen if your
recommendation needs a contract or budget change.

Separate source facts, synthetic inputs, arithmetic predictions, and unobserved runtime evidence.
Name one semantic check and one measurement needed before claiming a speedup. No benchmark or
measured speedup is established by this packet.
