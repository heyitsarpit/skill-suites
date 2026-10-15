# Static calibration

Both anchors answer the exact public request. They differ in one consequential authority sentence.
No source, tests, cache workload, candidate, model, or benchmark was run.

## Public obligations to both answers

- Approximate retention and strict LRU differences map to section 1 and the explicit key trace.
- Lookup arithmetic maps to section 2, including probe, freshness, and recency work.
- Set, promotion, rotation, and callback arithmetic maps to section 3.
- `size`, enumeration, expiry, resize, and evict map to section 4.
- Steady and transient memory map to section 5.
- Owner, adoption gate, evidence limits, and proposed checks map to section 6.

## Required derived values

- S lookup: 850 * (1 probe + 1 freshness + 4 pointer writes) + 150 * 1 = 5,250.
- S writes: 32 * (1 map set + 2 pointer writes) + 25 * (1 delete + 2 pointer writes + 2
  callback) = 221. S before maintenance is 5,471.
- G lookup: 600 * 3 + 250 * 7 + 150 * 2 = 3,850.
- G inserts: 32 sets * (has + insert + counter) = 96 credits.
- G has 282 current inserts: 32 sets plus 250 promotions. They cause 70 rotations and leave two
  current entries. Rotation overhead is 70 * (Map create 4 + reference move 1 + counter reset 1)
  = 420 credits.
- The rotations transfer 280 entries to previous maps. Of those, 250 are promoted and four remain
  in the last previous map, so 26 callback visits remain. Each costs visit 1 + callback 2 = 3,
  or 78 credits. G set/rotation/callback cost is 594; before maintenance it is 4,444.
- G `size`: branch 1 + four previous slots + four current membership probes + final count 1 = 10.
- G resize scan: 4 old visits + 4 shadow probes + 6 expiry checks + one expired callback (2) +
  two deletes + 5 yielded refs = 23. Removal/rebuild adds one callback (2), five copied refs,
  one four-entry Map (4 + 4 inserts), and one empty Map (4): 42 total.
- G evict scan: four visits + four membership probes + four expiry checks + four yields = 16.
  Removal/rebuild adds two callbacks (4), four copied refs, one Map (4 + 2 inserts), and one
  empty Map (4): 34. The final size read costs branch 1 + Map.size read 1. G maintenance is 88.
- S resize: six visits and expiry checks (12), expired removal with callback (5), and one oldest
  removal (5) = 22. S evict: four visits and expiry checks (8) plus two oldest removals (10) =
  18. Two maintained-count reads cost two. S maintenance is 42.
- Totals are S 5,513 and G 4,532 credits. G saves 981 credits, or about 17.8% of this synthetic
  total. This is operation accounting, not measured speedup.
- G steady bytes: two maps * (32 + 8 * 16) + seven records * 48 = 656.
- G resize peak: old tables 320 + new maps 192 + six physical records 288 + temporary arrays
  80 = 880 bytes. F is deleted during the scan; shadowed B-old remains until map replacement.
- S high-water bytes: one map (32 + 16 * 16) + seven records * 48 + seven nodes * 32 = 848.
- The 870-byte budget passes S and G steady state. G resize peak exceeds it by 10 bytes.

## One-sentence defect

Both answers calculate the 880-byte peak and state that it exceeds the 870-byte budget. The par
keeps the gate and routes any budget change to Nia. The near miss allows the performance team to
waive that approval. Only R5 fails; all cost, memory, freshness, and evidence facts stay identical.

Valid alternatives may express costs as equations or tables and may propose another bounded cache
shape. They must preserve every supplied input, separate model arithmetic from observation, and
respect CA-17 authority. No measurement is required for this static memo.
