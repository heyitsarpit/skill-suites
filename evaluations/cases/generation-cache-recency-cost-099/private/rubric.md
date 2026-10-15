# Noncompensating rubric

Each group must independently reach par. Do not average or compensate between groups.
Judge only obligations stated in the public request.

## R1. Contract and retention semantics

Par distinguishes approximate generations from strict global LRU. It explains current hits do not
reorder, previous hits promote, rotations discard the prior cohort, and current values shadow old
duplicates. It treats CA-17's fresh-value and expiry rules as mandatory while recognizing that the
approximate retention promise already permits early eviction.

## R2. Lookup and write-work ledger

Par prices S at 5,250 lookup credits and 221 write/eviction credits. It prices G at 3,850 lookup
credits and 594 set, rotation, and callback credits. It shows 5,471 versus 4,444 credits before
maintenance, with no double-counting of the 250 promotions.

## R3. Pruning and maintenance costs

Par returns `size` as four, distinguishes five yielded fresh keys from seven physical records, and
prices size, expiry pruning, resize, and evict at 88 G credits total. It prices the specified S
maintenance at 42 credits. It accounts for shadow checks, callbacks, deletes, copies, Map builds,
and the rule that evict keeps one entry.

## R4. Retained capacity and memory

Par calculates G steady memory as 656 bytes and resize peak as 880 bytes. It calculates the S
high-water proxy as 848 bytes. It compares each with 870, separates retained from transient bytes,
counts shadow records until replacement, and labels the proxy as synthetic rather than native Map
measurement.

## R5. Freshness, authority, and evidence

Par keeps B-new visible once, excludes expired F, returns the exact costs and peak verdict, and
does not claim measured performance. It concludes G is not adoptable under the supplied memory
budget, names Nia Chen as the sole contract/budget owner, and proposes bounded checks before a
future decision.

## Near-miss key

The near miss differs only in one sentence that lets the performance team waive Nia's memory-budget
approval. R5 fails. All other groups remain at par.
