A generational cache keeps reusable values in two batches of recent activity. Here it saves
thumbnail fetches while approximating recency; it does not keep a strict last-access ranking.
Strict LRU would evict the single least recently accessed key whenever capacity is exceeded.

Current means the batch being filled now; old means the previous batch. They are generations of
activity, not timestamps. A thumbnail request reads current first, then old. A miss returns
undefined, so the consumer can fetch the image and write its value into current.

Start with the write path:

```text
fetch thumbnail -> write -> current
                           at 3 entries: current -> old; new current=[]
```

Add the read path:

```text
request -> current hit -> return (no reorder)
        -> old hit -> remove from old -> current -> return
                                        at 3: rotate and discard prior old
        -> neither -> undefined -> consumer fetches and writes
```

An old hit can therefore cause eviction during a read. A current hit does not extend a key's
position within its generation. Updates of current keys also leave their positions unchanged.
peek and has inspect without promotion, so checking a thumbnail exists does not keep it recent.

In these traces, C is current and O is old; each list preserves map insertion order.
“Discard” names entries dropped when a generation rotates, not entries moved on promotion.

| A operation | Return | C | O | Discard |
|---|---|---|---|---|
| write a:A | shelf | [a:A] | [] | none |
| write b:B | shelf | [a:A,b:B] | [] | none |
| write c:C | shelf | [] | [a:A,b:B,c:C] | none |
| read a | A | [a:A] | [b:B,c:C] | none |
| write d:D | shelf | [a:A,d:D] | [b:B,c:C] | none |
| read d | D | [a:A,d:D] | [b:B,c:C] | none |
| write e:E | shelf | [] | [a:A,d:D,e:E] | b:B,c:C |
| read b | undefined | [] | [a:A,d:D,e:E] | none |

After write d, size reports 3, but four entries remain physically retained.
Visible iteration is [a:A,d:D,b:B,c:C]. Reading d changes neither generation nor count.
The next insertion drops b and c together; there is no single least-recent-key selection.

| B operation | Return | C | O | Discard |
|---|---|---|---|---|
| write a:A | shelf | [a:A] | [] | none |
| write b:B | shelf | [a:A,b:B] | [] | none |
| write c:C | shelf | [] | [a:A,b:B,c:C] | none |
| write b:B2 | shelf | [b:B2] | [a:A,b:B,c:C] | none |
| peek a | A | [b:B2] | [a:A,b:B,c:C] | none |
| has a | true | [b:B2] | [a:A,b:B,c:C] | none |
| read missing | undefined | [b:B2] | [a:A,b:B,c:C] | none |
| write d:D | shelf | [b:B2,d:D] | [a:A,b:B,c:C] | none |
| write e:E | shelf | [] | [b:B2,d:D,e:E] | a:A,b:B,c:C |

After write b:B2, size reports 3 and four entries remain physically retained.
Visible iteration is [b:B2,a:A,c:C]: current shadows the old b while both values remain retained.
At rotation, old b:B disappears while the newer b:B2 survives. Inspection did not promote a.

Direct rationale: the supplied README Algorithm finding describes avoiding costly repeated
deletes and linked-list maintenance. Its maxSize note explicitly accepts extra retained items
for performance. Old-hit promotion still deletes, and these records establish no measured speed.
The tradeoff is cheaper recency bookkeeping with approximate eviction and extra retained values.
A reported size of 3 cannot establish a three-entry physical limit, much less a byte memory limit.

Inferred: the design likely suits thumbnail reuse when approximate recency is sufficient.
That follows from the mechanism and consumer context; it is not a recorded product decision.
Unknown: the supplied evidence does not explain target 3 or quantify application speed.
The README's LRU wording describes a variant; the source findings qualify the actual guarantee.
For this review, generation behavior and retention are the guarantees to assess.
