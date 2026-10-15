# Noncompensating rubric

Every group must independently reach par. Do not average scores.
Judge the supplied memo only against public obligations.

## R1. Decode versus storage reuse

Par distinguishes destination allocation from decode work. It explains len(dst)
versus cap(dst), disjoint input, borrowed output, and why same-length B2 needs Decode.
It does not call capacity reuse a decoded-result cache.

## R2. Work removed and remaining

Par reports exact g17, g18, and g20 call, decoded-byte, copy, and allocation counts.
It distinguishes full rebuild, changed-segment rebuild, copied siblings, and reused
unchanged segments. It does not turn operation counts into latency claims.

## R3. Result equivalence

Par gives the exact Left, Middle, Right, and Root values for all three generations.
It keeps changed input bytes and output ownership intact across each update.
It rejects publication of a partial segment after an error.

## R4. Ownership and memory

Par calculates distinct backing peaks for each compared plan, counts shared segments
once, and applies the 42-byte budget. It explains immutable pinned generations,
scratch lifetime, final-owner destinations, and error cleanup.

## R5. Incremental validity and freshness

Par reuses only dependencies proven unchanged by the complete g17-to-g18 journal.
It rebuilds from g20's authoritative inputs after the missing lineage, and publishes
only when authority still matches. It names evidence needed to compare total work.

Strong answers make the work ledger and authority gates easier to audit.
Insufficient answers omit or violate any binding obligation above.
