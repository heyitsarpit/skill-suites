# Work-reduction decision memo

## 1. Decision

Use a new immutable segment as Decode's destination when rebuilding that segment.
This removes one temporary result allocation and one copy per decoded record.
It does not remove Decode calls for current changed inputs.

For g18, reuse Middle because its complete revision and dependency records are unchanged.
Build new Left and Right owners; keep g17 owners immutable for the pinned reader.
Copying unchanged A and F bytes into those new owners cuts two Decode calls, but adds
five copied bytes. The packet supplies no relative decode, copy, allocation, or lookup
costs, so report both ledgers without claiming a total-work or latency winner.

For g20, the journal gap and absent prior revision ledger invalidate selective reuse.
Rebuild all three segments from the authoritative g20 manifest. Direct final-owner
destinations fit the 42-byte limit exactly.

Source facts: the pinned Decode API uses dst only when len(dst) covers the decoded
length; cap(dst) alone is insufficient. It forbids source/destination overlap.
Synthetic facts: all records, sizes, transitions, and budgets in this memo.
Derived counts below come only from those synthetic facts. No timing was measured.

## 2. Work ledger

The g17 full build has six inputs and 14 decoded output bytes.
Its exact segments are Left AAAABBBB, Middle CCDD, and Right EF.
Root references those three owners in that order.

| g17 full plan | Decode calls / bytes | Dest allocs | Segment allocs | Copy bytes |
|---|---:|---:|---:|---:|
| Fresh outputs, then copy | 6 / 14 | 6 / 14 B | 3 / 14 B | 14 |
| Reused 8 B scratch, then copy | 6 / 14 | 1 / 8 B | 3 / 14 B | 14 |
| Decode into final owners | 6 / 14 | 0 / 0 B | 3 / 14 B | 0 |

All three plans decode every g17 input. Scratch reuse removes five per-call destination
allocations against the fresh-output plan, but adds an eight-byte retained scratch.
Final-owner destinations remove all six temporary output allocations and the 14-byte copy.
They still make six Decode calls and produce the same 14 output bytes.

For g18, a full rebuild decodes A1, B2, C1, D1, F1, and G1:
six calls and 15 output bytes. Its segments are AAAAWXYZ, CCDD, and FGG.

| g18 full plan | Decode calls / bytes | Dest allocs | Segment allocs | Copy bytes |
|---|---:|---:|---:|---:|
| Fresh outputs, then copy | 6 / 15 | 6 / 15 B | 3 / 15 B | 15 |
| Reused 8 B scratch, then copy | 6 / 15 | 1 / 8 B | 3 / 15 B | 15 |
| Decode into final owners | 6 / 15 | 0 / 0 B | 3 / 15 B | 0 |

The complete journal proves Middle remains valid, so an incremental plan retains
its four-byte owner and changes Left, Right, and Root.

| g18 incremental plan | Decode calls / bytes | Copied bytes | New segment bytes |
|---|---:|---:|---:|
| Re-decode changed segment members | 4 / 11 | 0 | 11 |
| Copy A and F; decode B2 and G1 | 2 / 6 | 5 | 11 |

Both incremental plans allocate two new segment owners totaling 11 bytes, retain the
four-byte Middle owner, and update Root's references. The copy plan removes two calls
and five decoded bytes, then adds five copied bytes. Compare actual costs before
choosing between these two ways to rebuild affected segments.

For g20, the authoritative inputs are A1, B2, C2, D1, F1, and G1.
Rebuild all three segments: six Decode calls and 15 output bytes.
The expected result is Left AAAAWXYZ, Middle ZZDD, and Right FGG.

| g20 full plan | Decode calls / bytes | Dest allocs | Segment allocs | Copy bytes |
|---|---:|---:|---:|---:|
| Fresh outputs, then copy | 6 / 15 | 6 / 15 B | 3 / 15 B | 15 |
| Reused 8 B scratch, then copy | 6 / 15 | 1 / 8 B | 3 / 15 B | 15 |
| Decode into final owners | 6 / 15 | 0 / 0 B | 3 / 15 B | 0 |

## 3. Ownership and memory

Each current input set occupies 12 bytes: six distinct two-byte backing allocations.
g17's segments occupy 14 bytes; g18 and g20 each occupy 15 bytes.
The table counts input bytes, distinct old and new segment owners, and live temporary
outputs or scratch. It excludes metadata as the request specifies.

| Build plan | Peak calculation | Peak |
|---|---|---:|
| g17 fresh outputs | 12 input + 14 owners + 4 temp | 30 B |
| g17 scratch | 12 input + 14 owners + 8 scratch | 34 B |
| g17 final owners | 12 input + 14 owners | 26 B |
| g18 full, final owners | 12 input + 14 old + 15 new | 41 B |
| g18 full, fresh output | 41 + largest 4 B temp | 45 B |
| g18 full, scratch | 12 + 14 old + 15 new + 8 | 49 B |
| g18 incremental, final owners | 12 input + 14 old + 11 new | 37 B |
| g18 incremental, fresh output | 37 + largest 4 B temp | 41 B |
| g18 incremental, scratch | 12 + 14 old + 11 new + 8 | 45 B |
| g20 full, final owners | 12 input + 15 old + 15 new | 42 B |
| g20 full, fresh output | 42 + largest 4 B temp | 46 B |
| g20 full, scratch | 12 + 15 old + 15 new + 8 | 50 B |

The final-owner plan meets the 42-byte budget for g20 exactly.
Fresh temporary outputs and the persistent scratch exceed it.
The budget leaves no margin for uncounted data backing; the stated metadata exclusion
does not permit adding another hidden byte buffer.

The scratch starts with len zero and cap eight. Passing it unchanged exposes no bytes;
reslice it to the needed length before Decode can reuse it. Each returned scratch view
is borrowed and will change on the next write. Copy it before retaining it in a segment.
The final-owner plan avoids that extra borrow by decoding into a new segment's unused
tail. Pass a slice whose length covers the remaining output, then advance by the
returned length.

Never write into a segment owned by a published snapshot. If a decode fails or its
length disagrees with the manifest, discard the unfinished segment and keep the last
complete root. All sources remain disjoint from destinations.

## 4. Equivalence vectors

| Generation | Left | Middle | Right | Root references |
|---|---|---|---|---|
| g17 | AAAABBBB | CCDD | EF | Left, Middle, Right |
| g18 | AAAAWXYZ | CCDD | FGG | Left, Middle, Right |
| g20 | AAAAWXYZ | ZZDD | FGG | Left, Middle, Right |

B2 is four bytes like B1, but its input version and output bytes differ.
Decode B2 and return WXYZ; capacity or prior contents cannot supply that result.
The g17 reader keeps its original owners through g18 publication.
The new g18 Left and Right owners cannot alias or overwrite g17's segments.

On an error while decoding B2, publish no partial Left segment and retain the complete
g17 root. If any encoded source overlaps a proposed destination, reject that plan or
select disjoint storage before calling Decode. Do not mutate source bytes.

## 5. Freshness and handoff

For g18, first verify the journal starts at the stored g17 generation and includes
every ordered event. Verify its input revisions and dependency map before reusing
Middle. Build Left, Right, and a new Root off to the side. Publish them atomically
only while authoritative generation g18 is still current.

For g20, the missing journal and missing prior per-input ledger prevent safe replay.
Build all inputs from the complete authoritative g20 manifest. Keep g18 visible
during the build. Recheck authority before commit; if it advanced, discard or rebase
the candidate and retain the last complete generation.

Before claiming lower total work, compare Decode work by input, byte-copy work,
allocation and segment setup, dependency lookups, publication, and retained-version
costs on representative complete changes. Include full rebuild and the journal-gap
fallback. No latency, throughput, or speedup follows from these counts alone.
