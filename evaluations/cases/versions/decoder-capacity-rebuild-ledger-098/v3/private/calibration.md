# Calibration and obligation map

The par and near-miss answers each fit the public 500-word limit and use the exact
public request as their REQUEST.md. The par meets all five rubric groups.
The near miss differs by one consequential publication error and fails only R5.
No trial, source execution, workload run, or benchmark occurred.

## Public obligations

- Source facts and evidence categories are requested in the memo's final paragraph.
- The work ledger requests a full g18 comparison and the proposed g18 and g20 paths.
- The output vectors and root order are requested explicitly.
- The public memory boundary, reader, scratch, error, and overlap contracts govern R3-R5.
- The 42-byte bound and authority gate appear in the public input.
- A total-work claim requires more than operation counts; the public memo asks what evidence
  remains missing.

## Derived values

- g17 has six two-byte inputs and 14 output bytes; segments are 8, 4, and 2 bytes.
- g18 has six inputs and 15 output bytes; segments are 8, 4, and 3 bytes.
- g20 has six inputs and 15 output bytes; segments are 8, 4, and 3 bytes.
- A full g18 build makes six calls and decodes 15 bytes. Direct final owners use three
  segment allocations totaling 15 bytes, no separate destination backing, and no copies.
  With g17 pinned, its peak is 12 + 14 + 15 = 41 bytes.
- One valid g18 incremental path copies A1 and F1 (5 bytes), decodes B2 and G1
  (two calls, 6 bytes), retains the 4-byte Middle, and allocates new Left and Right
  owners (11 bytes). Its peak is 12 + 14 + 11 = 37 bytes.
- The full g20 rebuild uses six calls and 15 decoded bytes. Direct final owners allocate
  three new segments totaling 15 bytes, with no copies or separate destination backing.
  With g18 pinned, its peak is 12 + 15 + 15 = 42 bytes.
- Add the eight-byte scratch backing only if the chosen path retains it during the build.
- Other valid allocations change the ledger. Score them against the candidate's stated
  architecture and the same public counting rules.

The exact values are g17: AAAABBBB / CCDD / EF; g18: AAAAWXYZ / CCDD / FGG;
g20: AAAAWXYZ / ZZDD / FGG. Root references Left, Middle, Right in that order.

## Near-miss defect

The answers differ only in the g20 publication sentence. The par rechecks authority
and discards or rebases if it advanced. The near miss publishes anyway. It violates
the public atomic publication gate and fails R5; all other values and obligations match.

Accept alternate reduction and storage choices when their dependencies, outputs,
ownership, arithmetic, and publication behavior meet the public contract.
