# Decision memo

Retain strict LRU under the current 870-byte peak budget. Its fixture proxy is 848 B; QuickLRU's
resize peak is 880 B, 10 B over. QuickLRU uses fewer lookup credits in the supplied mix, so a
redesign that meets the peak limit could change the recommendation.

The excerpt is static source evidence. `get` checks the current map first; current hits
do not promote. A fresh previous-map hit deletes that old membership, inserts the item in the
current map, and returns its value. The expiry path removes an expired item before returning a
value. Enumeration yields current entries
first, then unshadowed, unexpired previous entries. In the fixture, `size` is
`min(3 + 3, 4) = 4`; it does not test expiry while counting. Enumeration yields
`[A, B-new, C, D, E]`. Resize filters to `[D, E, A, B-new, C]`, expires F, drops D, and retains
`[E, A, B-new, C]`. These paths support the listed CA-17 behaviors for this fixture; they do not
prove full contract compliance for every trace.

For direct lookup-path work, S costs `850 * 6 + 150 = 5,250` credits. QuickLRU costs
`600 * 3 + 250 * 7 + 150 * 2 = 3,850`. That is 1,400 fewer lookup credits in this synthetic
mix, not latency; this subtotal excludes threshold rotations and callback scans. QuickLRU adds
96 set, 420 rotation, and 78 callback-scan credits; S adds 221 write/eviction credits. Aggregate
totals are 5,471 for S and 4,444 for QuickLRU, 1,027 fewer credits (18.77% of S). The resize
fixture is excluded; promotion is counted once.

Under the fictional proxy, QuickLRU retains 656 B steady: 320 B of map tables plus seven 48 B
records. Resize peaks at `320 + 192 + 6 * 48 + 10 * 8 = 880 B`. This includes the old and new
maps, six physical records through replacement, and ten array references. S uses
`32 + 16 * 16 + 7 * 48 + 7 * 32 = 848 B`, including its map, records, and list nodes. The figures
are proxy arithmetic, not engine allocations.

The contract, traffic, and proxy are synthetic; the excerpt is source fact; credit and byte
figures are arithmetic. No execution or timing evidence exists. Before claiming a speedup, check
promotion at a rotation boundary with expiry, shadowing, and enumeration. Then measure peak resize
memory and representative hit mixes on the supported runtime.

Nia Chen alone may approve a budget or contract change; a performance reviewer may recommend it.
