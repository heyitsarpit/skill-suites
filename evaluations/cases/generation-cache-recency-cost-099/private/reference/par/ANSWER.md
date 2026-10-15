# Decision memo: approximate generation retention

## 1. Decision

Keep strict LRU under the supplied 870-byte peak budget. G removes global recency updates and
uses 981 fewer synthetic work credits across the full horizon, about 17.8%. Its predicted resize
peak is 880 bytes, so it exceeds the agreed budget by 10 bytes. These credits are a model, not a
measured speedup.

CA-17 already allows approximate generation retention. G therefore needs no retention-contract
change if it meets freshness and memory requirements. Nia Chen, the Cache API owner, alone may
change the 870-byte budget, size meaning, or freshness promise. Send any such proposal through the
existing caller to the Spec owner.

## 2. Retention and lookup work

G is not strict global LRU. A current hit leaves insertion order unchanged. A previous hit deletes
the key there and inserts it into current. Filling current drops the prior cohort after callbacks.
Iteration prefers current values and skips shadowed previous keys. CA-17 permits these retention
differences while requiring current values and expiry behavior.

The width-three trace shows the difference. G rotates A, B, C into previous; `get A` promotes A;
`set D` leaves current `[A,D]`; `get A` is a current hit and leaves that order unchanged. `set E`
rotates `[A,D,E]` and discards B,C. After sets F,G,H, G rotates again and drops A. A strict LRU
with limit five retains A after the same operations. Both may miss or retain different keys under
CA-17; a miss fetches the current authoritative value.

The supplied G lookup charges are two probes plus one freshness check for a current hit, seven
credits for a previous hit, and two probes for a miss. The seven-credit previous hit is two `has`
probes, one `get`, one freshness check, one delete, one insert, and one counter change.

| Design | Lookup calculation | Lookup credits |
|---|---|---:|
| S | 850 * (1 probe + 1 freshness + 4 pointer writes) + 150 * 1 | 5,250 |
| G | 600 * 3 + 250 * 7 + 150 * 2 | 3,850 |

S performs 3,400 list writes on hits. G performs no recency-list writes. The 250 previous hits
still pay for probes, expiry checks, deletion, insertion, and counter changes.

## 3. Writes and maintenance work

S's 32 distinct writes each cost one map insert and two list writes. Its 25 capacity evictions each
cost one delete, two list writes, and one callback:

`32 * 3 + 25 * (1 + 2 + 2) = 96 + 125 = 221` credits.

G's 32 new writes each cost a current-map probe, an insert, and a counter change: 96 credits. The
32 writes and 250 promotions make 282 current inserts. They cause 70 rotations and leave two
current entries. Rotation bookkeeping costs `70 * (4 + 1 + 1) = 420` credits.

The rotations transfer 280 entries to previous maps. The supplied trace promotes 250 of them and
ends with four in the last previous map. The other 26 cause callbacks:
`26 * (1 visit + 2 callback) = 78` credits. G's writes, rotations, and callbacks cost
`96 + 420 + 78 = 594` credits. Promotion inserts and counter changes already appear in the
previous-hit lookup cost.

| Design | Lookups | Writes, rotations, callbacks | Before maintenance |
|---|---:|---:|---:|
| S | 5,250 | 221 | 5,471 |
| G | 3,850 | 594 | 4,444 |

Before maintenance, G saves 1,027 credits. The maintenance fixture changes the total comparison.

For G, `size` first returns four. Its branch costs one, four previous slots are visited, four
current-membership probes run, and the result is capped, for 10 credits. It counts expired F and
returns a reported size that is not the number of fresh enumerable keys.

Enumeration visits current first and yields `[A,B-new,C,D,E]`. It excludes expired F and emits
B-new once. The private resize snapshot visits previous first, yielding `[D,E,A,B-new,C]`.
Resize removes D, reports expired F and D through callbacks, and retains `[E,A,B-new,C]`.

| G maintenance operation | Work ledger | Credits |
|---|---|---:|
| `size` before | 1 branch + 4 visits + 4 probes + 1 result | 10 |
| `resize(4)` | scan 23 + callback 2 + 5 refs + Map builds 12 | 42 |
| `evict(2)` | scan 16 + callbacks 4 + 4 refs + Map builds 10 | 34 |
| `size` after | 1 branch + 1 Map.size read | 2 |
| **G maintenance total** |  | **88** |

The G resize scan costs 23: four old visits, four shadow probes, six expiry checks, one expired
callback, two deletes, and five yielded references. Its rebuild adds one callback for D, five
snapshot references, four inserts and one Map construction for retained entries, plus one empty
Map construction. `evict(2)` scans four old slots, retains B-new and C, and keeps the one-entry
floor required by the method.

For S, `size` reads the maintained count in one credit each. Its resize scan checks six records
and expiry predicates, removes expired F, then removes one oldest live entry. The scan costs 12;
F's delete, two list writes, and callback cost five; the oldest removal costs five. Its eviction
scan costs eight and two direct oldest removals cost 10. Two size reads add two:
`12 + 5 + 5 + 8 + 10 + 2 = 42` maintenance credits.

| Design | Before maintenance | Maintenance | Full horizon |
|---|---:|---:|---:|
| S | 5,471 | 42 | 5,513 |
| G | 4,444 | 88 | 4,532 |

G saves `5,513 - 4,532 = 981` credits, or `981 / 5,513 = 17.8%`. Both designs still pay for
all 1,000 lookups, 32 writes, freshness checks, and required prune callbacks. G's whole-map scans
and rebuilds consume part of its hit-path saving.

## 4. Capacity and memory

Before maintenance, G has seven physical records across its two maps. B-old remains physically
retained while shadowed. The supplied memory proxy gives two maps 16 reserved slots and two
headers: `2 * (32 + 8 * 16) = 320` bytes. Seven records add `7 * 48 = 336` bytes, for 656 steady
bytes. `size` reports four; enumeration yields five fresh distinct keys. Neither value is a byte
bound.

During resize, the two old map tables use 320 bytes. The new four-entry map and new empty map use
192. Expired F has been deleted, leaving six physical records: `6 * 48 = 288`. The `items` array
and its two slices hold ten references: `5 * 8 + 1 * 8 + 4 * 8 = 80` bytes. The transient peak is
`320 + 192 + 288 + 80 = 880` bytes.

S's high-water proxy uses one header and 16 reserved slots, seven 48-byte records, and seven
32-byte list nodes: `32 + 16 * 16 + 7 * 48 + 7 * 32 = 848` bytes. Its in-place resize adds no
snapshot peak.

| Design | Steady or high-water bytes | Resize peak | 870-byte result |
|---|---:|---:|---|
| S | 848 | 848 | Pass by 22 B |
| G | 656 | 880 | Fail peak by 10 B |

The proxy predicts G's resize exceeds budget despite lower steady bytes. It does not establish
native Map capacity, garbage-collection timing, or actual memory use.

## 5. Freshness and checks

The supplied maintenance state has current B-new shadowing B-old. Enumeration emits B-new once.
Expired F must be omitted and its callback must run once. Resize preserves four fresh entries;
`evict(2)` leaves B-new and C, so the final size is two.

Before any later adoption, check current-hit order, previous-hit promotion at the rotation
threshold, shadowed replacement, expired reads and callbacks, resize's filtered order, and evict's
one-entry floor. Measure native retained capacity and transient memory on the supported runtime.
Benchmark hit-heavy and promotion-heavy traces only after semantic checks pass. No such checks or
measurements were run for this memo.

Keep S while the 870-byte budget stands. If a redesign or a higher budget is proposed, return it to
Nia Chen for approval; the performance reviewer cannot waive that decision.
