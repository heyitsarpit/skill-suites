# Static calibration

The anchors answer the bounded request. The near miss changes only the budget-approval sentence.
No source, tests, cache workload, candidate, model, or benchmark was run.

## Public obligations

- R1: source excerpts for get/promotion, expiry, enumeration, resize, and `size`; CA-17.
- R2: synthetic lookup classes, traffic, and work-credit table.
- R3: resize fixture, memory proxy, and 870-byte budget.
- R4: public contract and Nia's stated approval boundary.
- R5: source, assumptions, arithmetic, unknowns, semantic check, and measurement.

## Work arithmetic

- S lookup: `850 * (1 probe + 1 freshness + 4 pointer writes) + 150 = 5,250`.
- S writes: `32 * (1 insert + 2 pointer writes) + 25 * (1 delete + 2 pointers + 2 callback)`
  = 221. S aggregate traffic: 5,471.
- QuickLRU lookup: `600 * 3 + 250 * 7 + 150 * 2 = 3,850`.
- QuickLRU sets: `32 * (has + insert + counter) = 96`.
- The 250 previous hits and 32 writes produce 282 current inserts, 70 rotations, and two current
  entries. Each rotation costs 4 + 1 + 1 = 6, or 420 credits.
- Rotations move 280 memberships into previous maps. The 250 promoted hits remove 250. Four
  previous entries remain at the horizon boundary, so 26 callback visits cost 26 * (1 + 2) = 78.
- QuickLRU set, rotation, and callback work is 96 + 420 + 78 = 594. Aggregate traffic: 4,444.
- The complete traffic totals differ by 1,027 credits. `1,027 / 5,471 = 18.77%` of S's total.
  Credits are not latency, and the resize fixture is excluded. A lookup-path subtotal excludes
threshold maintenance; R2 does not require this full ledger.

## Fixture and memory arithmetic

- Initial maps use `2 * (32 + 8 * 16) = 320 B`; seven physical records use 336 B. Steady total:
  656 B.
- The `size` getter counts three current entries plus three unshadowed old entries, capped at four.
  It does not check expiry, so F can remain in the report until an expiry path removes it.
- Enumeration visits current entries and yields them once, then yields unshadowed, unexpired old
  entries. The fixture's public order is `[A, B-new, C, D, E]`.
- Resize's filtered snapshot is `[D, E, A, B-new, C]`; it expires F, removes D, and retains
  `[E, A, B-new, C]`.
- Old maps use 320 B; replacement maps use 192 B. Six physical records remain before replacement
  (288 B), including B-old. Three arrays hold ten references (80 B). Peak: 880 B, 10 B above
  budget. The proxy counts physical records through replacement and does not duplicate values.
- S uses one 32 B header, 16 slots (256 B), seven records (336 B), and seven nodes (224 B):
  848 B, or 22 B under budget. Its in-place resize adds no snapshot peak.
- Anchors may cite a subset of correct calculations if the chosen comparison is decision-relevant.
  A valid alternative may use different accounting when it respects the public credit rules.

## Alternative recommendations

The anchor retains S because the QuickLRU fixture exceeds the current peak budget despite lower
lookup credits. A par answer may defer that source, retain a compliant alternative, or propose a
new design that meets all public requirements with a sound work and memory account. Do not treat
this example as a preselected outcome. A budget change requires Nia's approval.
