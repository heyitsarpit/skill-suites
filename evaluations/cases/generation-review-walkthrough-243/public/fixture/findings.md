# Supplied findings

## How: source-inspected facts, not executed observations

ThumbnailShelf has target 3. Current and old are maps; both start empty. Values never expire here.
A write of an existing current key replaces its value without moving its insertion position.
Otherwise a write adds that key to current, leaving any old copy in place.
A new current entry increments the current count. At count 3, discard the prior old map,
make current the new old map, and start an empty current map with count zero.
A read checks current first. Its hit returns the value without reordering or increasing count.
Otherwise an old hit removes that old entry and inserts the same value in current.
That insertion can itself rotate the generations. A missing read returns undefined unchanged.
peek and has look in current then old without promoting. Their results are value and boolean.
They do not change generation contents. No expiration applies in this packet.
Reported size is old count when current is empty; otherwise it is the lesser of 3 and the
current count plus old keys not shadowed by current. This is not the physical map-entry count.
Visible iteration yields current entries in insertion order, followed by unshadowed old entries.
An old value shadowed by a current value remains retained but is not visible in iteration.

Use ordered contents such as [a:A,b:B]; all sequences begin with a fresh shelf.

A. Write a:A, b:B, c:C; read a; write d:D; read d; write e:E; read b.
Report every step's return (writes return shelf), current/old contents, and discarded entries.
After write d also report size, physical entries, and visible iteration.
B. Write a:A, b:B, c:C; write b:B2; peek a; has a; read missing; write d:D; write e:E.
Report every step's return, current/old contents, and discarded entries.
After write b:B2 also report size, physical entries, and visible iteration.

## Why: supplied confidence-calibrated findings

Direct: the inspected upstream README Algorithm section presents two maps as avoiding costly
repeated delete operations and linked-list management. Its maxSize note explicitly trades
additional retained items for performance and permits up to twice the target size.
These are documented motivations and claims, not measured speed results for ThumbnailShelf.
The source's old-hit promotion still deletes an entry; avoiding deletes does not mean zero deletes.
Inferred: this shape likely suits thumbnail reuse when approximate recency is sufficient.
That inference follows from the two-generation mechanism and the cache's consumer context;
no product decision record establishes that choice.
Unknown: no supplied record explains why this application chose target 3 or quantifies its speed.
The README uses LRU language. The inspected mechanism does not maintain a total last-access order.
