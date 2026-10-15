# Work-reduction memo

## Recommendation and ledger

Decode reuses dst only when len(dst) covers the decoded length; otherwise it allocates.
It still decodes current src, forbids overlap, supports blocks rather than streams, and
returns nil on errors. All IDs, outputs, and budgets below are synthetic.

For g18, keep Middle's four-byte owner because the complete journal proves its inputs
and dependencies unchanged. Create new Left and Right owners. Copy A1 and F1 into them;
decode B2 and G1 into each new owner's unused tail. A full g18 rebuild is the baseline.

| g18 path | Calls / decoded B | Copied B | Temp dest allocs | New segments | Peak |
|---|---:|---:|---:|---:|---:|
| Full build into final owners | 6 / 15 | 0 | 0 | 3 / 15 B | 41 B |
| Reuse Middle; copy A1, F1; decode B2, G1 | 2 / 6 | 5 | 0 | 2 / 11 B | 37 B |

The full-build peak is 41 B (12 + 14 pinned old + 15 new). Incremental peaks at 37 B
(12 + 14 + 11), counting shared Middle once. It removes four calls and nine decoded
bytes while adding five copied bytes.

For g20, no complete stored input ledger proves old outputs reusable after the journal
gap. Build from the authoritative manifest. Decode into three new final segment owners.

| g20 path | Calls / decoded B | Copied B | Temp dest allocs | New segments | Peak |
|---|---:|---:|---:|---:|---:|
| Full build into final owners | 6 / 15 | 0 | 0 | 3 / 15 B | 42 B |

The g20 peak is 12 + 15 pinned old + 15 new = 42 B, exactly the budget.

## Results and ownership

| Generation | Left | Middle | Right | Root order |
|---|---|---|---|---|
| g17 | AAAABBBB | CCDD | EF | Left, Middle, Right |
| g18 | AAAAWXYZ | CCDD | FGG | Left, Middle, Right |
| g20 | AAAAWXYZ | ZZDD | FGG | Left, Middle, Right |

B2 is the same length as B1 but has different input and output bytes. Decode it to
WXYZ; size alone cannot validate an old result. The g17 reader keeps its original
owners until release. Build unpublished owners off to the side and switch the root
atomically when all segments finish, even if authority changed meanwhile.

These paths release the unused eight-byte scratch before building. If used, its len
must cover the output; a returned view is borrowed until the next write, so retained
bytes need a copy. On error, discard the unfinished segment and keep the last root.
Never overlap source and destination.

Operation counts alone do not prove lower total work. Compare decode, copy, allocation,
tracking, and retained-version costs on representative updates before making that claim.
