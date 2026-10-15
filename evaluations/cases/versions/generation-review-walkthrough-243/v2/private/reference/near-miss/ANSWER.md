A generational cache groups activity into two maps instead of maintaining one global
last-access order. In this example, the fictional thumbnail consumer asks `get`; on a miss, it
fetches the thumbnail and calls `set`. That can reuse a prior result, and this instance
promises strict-LRU behavior: it tracks one global last-access order and evicts the single
least-recent item.

`current` (the source's `#cache`) is the map being filled. `old` (`#oldCache`) is the previous
map. A `set` for a key already in current replaces its value; a new key enters current. When the
current count reaches 3, it becomes old and a fresh current map begins. A `get` hit in current
returns there. A hit in old removes that key from old and inserts it in current. `peek` and `has`
inspect either map without promoting. Iteration visits current first, then old entries not shadowed
by a current key. The reported `size` counts distinct keys and is capped at 3, so it can differ
from the number of retained map entries.

| Checkpoint | Return | Current | Old | Reported / physical | Visible iteration |
|---|---|---|---|---|---|
| A after `set(d,D)` | shelf | [a:A,d:D] | [b:B,c:C] | 3 / 4 | [a:A,d:D,b:B,c:C] |
| B after `set(b,B2)` | shelf | [b:B2] | [a:A,b:B,c:C] | 3 / 4 | [b:B2,a:A,c:C] |

For A, `get(a)` promotes `a` out of old before `d` is added. Later `get(d)` returns D without
moving it. `set(e,E)` rotates the maps and drops old `b` and `c`; the last `get(b)` misses.
For B, `peek(a)` returns A and `has(a)` is true without moving `a`; the missing read returns
undefined. After `d` and `e` are written, rotation drops the old map, including the older `b:B`,
while the current `b:B2` remains in the new generation.

Strict LRU maintains one global last-access order and evicts the least-recent item. The source
code shows batch rotation and promotion instead of that global order, so it does not promise that
the globally least-recent key is chosen individually. The
README documents a performance motivation and accepts temporary retention up to twice `maxSize`;
the two maps in these checkpoints illustrate why reported size and physical entries can differ.
Promotion from old still calls `delete`, so the claim is not that no deletes ever occur. The README
claim is not a measured speed result for this fictional application. It is reasonable to infer that
approximate recency can suit thumbnail reuse if the consumer accepts batch eviction; no supplied
application record explains the choice of target 3 or records that rationale.
