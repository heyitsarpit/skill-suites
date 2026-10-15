# Independent review: exclusive decoder correctness v2

Verdict: FAIL. Do not freeze this v2 snapshot.

Case aggregate SHA-256: `a47c35380faadec5de09083550749a6c7a837a799aa299cfa0762a0ca3acc226`.
V2 snapshot file SHA-256: `889abab610960b5f2bff32ad0a46e03948448267bc10753f3912b0000bdf0fe9`.
V2 freeze: not created. Preserved v1 freeze SHA-256:
`28d179529f5deea44d28ae511fa97e69bc0a23dd1e6bfd14bb7545f6a7ef585a`.

## Blocking findings

1. The near-miss anchor contradicts its own transition. At line 16 it says an admitted decode
   keeps the current lease until a new successful lease is published. At line 34 it says the
   decode invalidates the old identity on every admitted attempt. These describe opposite
   behavior. This makes the complete near-miss internally inconsistent and its D4 calibration
   unreliable. Correct the line 34 contract to match the intended retained-lease defect, then
   recheck the anchors differ in only that behavior.

2. The distinct Copy1 target does not establish that the prior lease backing is overwritten.
   Lines 101-104 of both anchors start with a three-byte V1 lease and then decode seven bytes,
   but do not establish destination capacity of at least seven. With capacity three, pinned
   Decode allocates a new destination when decoded length exceeds len(dst), so the literal
   writes `abc` into that new allocation. The prior lease still reads `xyz`; the claimed changed
   old-lease bytes are not established. Before creating the `xyz` lease, explicitly establish
   retained capacity >= 7 in the same Session (for example, a successful eight-byte decode),
   or otherwise bind the target to a reused destination. Then retain the `abc` expectation.

## Checks that passed

- Read-only packet guards pass for v1 and v2. Public request and both reference REQUEST files
  are byte-identical. V1 case aggregate SHA-256:
  `8e57fadde36f734a18e66ec825d161577a8ca7d2a33b4f16f433af04676f2986`.
- The selected Snappy checkout HEAD is `9ae09f520e93143c782aa6088d18a5e300c69dd0`.
  Verified hashes: `decode.go` d18764a5aff355a9ee3bbe7619b04b9e81a2578a94de0d2347dcc59bea6813e6;
  `decode_other.go` 5a9ba6d9ec2a2a11998d7876df498ff6890f45527f75aeda900c6ead61c86e12;
  `decode_amd64.s` dac5b5604d2c92976cc13b11036d746b66f56164c41af2df80e362f3f4381680;
  LICENSE f69f157b0be75da373605dbc8bbf142e8924ee82d8f44f11bcaf351335bf98cf.
- Source behavior matches V3: `03 08 61` declares a three-byte literal and supplies one byte.
  The generic path checks the full literal length before copying; amd64 checks source and
  destination bounds before `memmove`. It returns `ErrCorrupt` without a prefix write.
- The Copy1 bytes `07 08 61 62 63 01 00` do copy literal `abc` before rejecting offset zero
  when the same destination has length at least seven. The missing setup is buffer reuse with
  the old lease, as described in finding 2.
- All four method pins match current skill bytes. Case metadata correctly selects case version
  2, rubric version 1, fixture version 2; v1 remains preserved. All authored v2 Markdown lines
  are at most 100 characters.
- Public-solution leakage and hidden rubric obligations: none found. Rubric dimensions map to
  public ownership, representation, dependency, vector, verification, and evidence-limit clauses.

Static inspection and identity checks only. No decoder execution, tests, candidate, model trial,
benchmark, case edit, v1 edit, registry edit, skill edit, snapshot edit, or freeze was performed.
