# Price approximate cache retention

Return a bounded work-reduction decision memo for the cache options below. Do not implement,
execute, benchmark, or change records. All traces, counts, costs, memory values, and role actions
are original synthetic inputs. They are not measured activity or performance claims.
This original public request and its synthetic inputs are CC0-1.0. The grant covers this file only.

## Approved contract and authority

Agreement CA-17 is synthetic and current. Nia Chen, the Cache API owner, approved approximate
generation retention. A cache need not preserve strict global least-recently-used order. It may
drop a still-fresh value at a generation boundary. A cache miss reads the authoritative current
value. A hit must return the latest successful set value and must never return an expired value.

For this contract, generation width C is four. At a public operation boundary, the design may
retain up to 2C-1 distinct keys across its current and previous generations. Its legacy `size`
report is capped at C and is telemetry, not an entry-count or byte bound. Enumeration returns each
unexpired key once, with a current-generation value shadowing an older value for the same key.
The incremental cache-memory peak budget is 870 bytes under the proxy below.

Nia alone may approve a change to freshness, reported-size meaning, the retention promise, or the
870-byte budget. A performance reviewer may recommend a change but cannot approve it. Route any
proposed contract change through the caller to the Spec owner; do not start that work.

## Compared designs

**Strict LRU (S)** holds at most seven entries in one map and a global recency list. Every fresh
hit moves its entry to the most-recent end. A miss reads the authoritative value.

**Generations (G)** uses current and previous insertion-order maps, each with width four. A new
entry increments the current count. When it reaches four, G reports evictions from the previous
map, makes the current map previous, and starts an empty current map. A current-map hit does not
change insertion order. A previous-map hit deletes that entry there and inserts it into current;
that promotion can trigger a rotation. Enumeration visits current entries first, then emits only
unshadowed, unexpired previous entries. `size` returns the previous-map size when current is empty;
otherwise it scans previous keys, excludes keys also in current, adds the current count, and caps
the result at four. Expired values are removed when a read or enumeration checks them.

The two designs satisfy CA-17's approximate freshness contract. They do not provide equivalent
retention order. The trace summary below is supplied for arithmetic; no replay was run.

## Synthetic traffic and work units

The horizon has 1,000 lookups and 32 writes of distinct keys. Both options return the current
authoritative value on every hit and miss in this supplied synthetic classification.

| Option | Current hits | Previous hits | Misses | Total hits |
|---|---:|---:|---:|---:|
| S | 850 | 0 | 150 | 850 |
| G | 600 | 250 | 150 | 850 |

Under G, every previous hit promotes. The 250 previous hits and 32 writes produce 282 current
inserts, 70 rotations, and two current entries at the end. The rotations transfer 280 map
memberships into previous maps. Of these, 250 are promoted later and four remain in the last
previous map; callbacks visit the other 26. The eviction callback is enabled. No expiry or
duplicate-key set occurs in this traffic. The 32 set keys are absent from prior entries and the
promotion trace. S starts with no entries, has a seven-entry limit, and evicts 25 entries during
these writes. Each G set probes current once; all 32 are absent there.

Use these synthetic work credits. Count every listed operation; do not call the credits latency.

| Operation | Credits |
|---|---:|
| Map probe, insert, or delete | 1 each |
| Freshness check | 1 each |
| Strict-LRU list pointer write | 1 each |
| Entry-slot visit or copied reference | 1 each |
| Eviction callback | 2 each |
| New Map construction | 4 each |
| Counter, reference, branch, or result update | 1 each |
| Map.size property read | 1 each |

Count four list pointer writes for each S hit: two detach and two attach writes. Count two for a
new S entry. Each S overflow deletion costs one map delete, two pointer writes, and one callback.
For G, count each current hit as two map probes plus one freshness check. Count each previous hit
as two `has` probes, one `get`, one freshness check, one delete, one insert, and one counter
change. Count each miss as the probes needed to check its maps. Count every G write, rotation,
and callback scan from the supplied behavior above.

## Synthetic maintenance fixture

Before maintenance, G has current `[A, B-new, C]` and previous
`[D, B-old, E, F-expired]`, in that order. Its current count is three. B-old is shadowed by B-new;
F has expired. The authoritative value for B is B-new. Enumeration must yield the current keys
and the unshadowed valid previous keys. `size` does not check expiration while counting.

Call `size`, then `resize(4)`, then `evict(2)`, then `size` again. For this fixture, count a slot
visit, each membership probe, each expiry check, each callback, each delete, each yielded or copied
reference, each Map construction, and each Map insertion using the table above. A callback costs
two. `resize` builds maps from its filtered ordered snapshot. `evict(2)` keeps at least one entry.

For S, the corresponding fixture has unique keys A, B-new, C, D, E, and F-expired in one map and
recency list. Its reported count is maintained in O(1). Before `resize(4)` and `evict(2)`, S
scans entries once for expiry, then removes oldest entries directly from its list. Both designs
call back once per expired or explicitly removed value.

## Memory proxy

These values are a fictional planning proxy, not JavaScript engine measurements. Count every
physical record, including a shadowed old B, until its map is replaced. Do not count one value
twice just because an array also references it.

| Resource | Proxy bytes |
|---|---:|
| Entry record holding key and value | 48 |
| Strict-LRU list node | 32 |
| Map header | 32 |
| Reserved Map slot | 16 |
| Snapshot-array reference | 8 |

At the high-water mark, each G map reserves eight slots. S reserves sixteen slots in one map.
During G resize, old maps remain live while new maps are built. The filtered `items` array has five
references; the removed and retained slices have one and four. A new four-entry G map reserves
eight slots; a new empty map reserves only its header. S resizes in place without a snapshot.
Compare steady retained bytes and transient peak bytes separately against 870 bytes.
Actual engine allocation and reclamation remain unknown.

## Required memo

1. State how G reduces recency work and why its retention differs from strict LRU.
2. Give separate lookup, write/rotation, and maintenance ledgers for S and G. Show totals and
   savings for the full synthetic horizon. State which work remains.
3. Compute the `size` result, enumeration result, expiry and shadow behavior, resize/evict counts,
   steady memory, and transient peak for each design. Apply the memory budget.
4. Decide whether either design is ready to adopt under CA-17. Name the owner for any needed
   contract or budget change. Give proposed correctness and measurement checks.
5. Separate supplied algorithm facts and contract inputs, arithmetic predictions, and observations
   still needed. Do not claim a benchmark or measured speedup.

Stop after returning the memo and bounded checks to the existing caller.
