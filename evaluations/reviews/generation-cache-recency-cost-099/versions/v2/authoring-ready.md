# Authoring handoff

Status: Ready for distinct independent review; not frozen, registered, or trialed.
Case: `generation-cache-recency-cost-099`.
Canonical v2 path: `skills/evaluations/cases/versions/generation-cache-recency-cost-099/v2/`.
Versions: case 2, rubric 2, fixture 2.

## Identity

Case aggregate SHA-256: `110573248db900515fdb70e92abd68fc6315a5970bd70e7994d4c11812431291`.
Snapshot: `skills/evaluations/reviews/generation-cache-recency-cost-099/versions/v2/snapshot.json`.
Snapshot SHA-256: `24f43b58316462f1f1e4ffb2bb898fb1ce4c9589789d1d5bbe2a9ebe806e3885`.
The aggregate covers the exact sorted case inventory using path-NUL-bytes-NUL records.

## Source and license

QuickLRU checkout is clean at `a2190ebdf8e455b95a7138803d274ff5ed57ebcd`.
Full `index.js`: 6704 bytes;
SHA-256 `500faa18fec161f8a4bbf89db83f4f6cc045b8e91ecb17a5214df7100522d7dd`.
The public excerpt copies 3168 exact source bytes from lines
30-38, 40-61, 68-83, 85-103, 105-135, 166-173, 181-203, 279-283, and 285-298.
Excerpt SHA-256: `7bd3681eae1b1dacb6f5b36b1fbd67817082d762808fc2fe6a9840d924cfb4f8`.
The upstream MIT license is copied byte-for-byte; SHA-256
`5c932d88256b4ab958f64a856fa48e8bd1f55bc1d96b8149c65689e0c61789d3`.
Attribution is retained in the public notice.

## Method and authoring pins

All 8 method bindings were rehashed from current files:
- `skills/AGENTS.md`: `29109a9bfc1d8a748cb1ce48302dfec8fbd035d98ab228c10e6a948dd44473be`
- `skills/design-for-performance/SKILL.md`:
  `0df602c3d539c5230cf9dadca1578fa956942ecfbf6ed5cd8de295a56c086299`
- `skills/design-for-performance/references/libraries-kernels.md`:
  `c1c2248bf8dacd5b71f6725f9a128f1807ecfc560f4951fe3ced7fdf23f3f937`
- `skills/keep-intent-aligned/SKILL.md`:
  `d4a5f5a6b15d8ebad6c2fe9311a98ac9768ee4aa3d25f2a1cf40b354cf3193ae`
- `skills/to-spec/SKILL.md`: `62aa856e4ee49e3c9f5526c3d116b7c1fa82504a5f19832be79807e38368f7f4`
- `skills/work-reduction/SKILL.md`:
  `37024ea35df63da9a17b04b1908c5ba62c5f158663b3fe308aeca8772f81e374`
- `skills/work-reduction/references/lifecycle.md`:
  `09f45f4d4dd392f86240cc31ade5cda8ed44cd0461e6b8a6b44109f5af71aa42`
- `skills/writing/SKILL.md`: `ff80066e77eadd05da03c4233993ad00a5ba794c960b03194df5db2d36d09618`

The external lane protocol, expanded scope, and leak audit were read and pinned:
- `evaluation-audits/2026-10-15-quality/parallel-lane-protocol.md`:
  `3ce66c39520ac254cb9a91b42b11639ab87f32c24061fc6b168ecbb62df30223`
- `evaluation-audits/2026-10-15-quality/expanded-scope.json`:
  `6833efd587553c487ff88626b8ce1e4d45d0b1087089fa076a2ec9d2a3ea1cf6`
- `evaluation-audits/2026-10-15-quality/method-leak-audit.md`:
  `eb4596dfd9b8db6f02371b51b48b37dddaeecbbfcbf76dfeba6e16c78581f32a`
The snapshot also binds current evaluation authoring guidance and planning files.

## Calibration and checks

The task asks for current/previous hit and expiry behavior, enumeration and size/resize behavior,
one work comparison, and a memory consequence within an eight-minute candidate window. The full
traffic ledger is optional. Both anchors are under 450 words and differ only in the budget-approval
sentence. Public and reference requests match byte for byte. Authored Markdown prose lines are at
most 100 characters; fenced source is exact.

Rechecked arithmetic: lookup credits are 5,250 for S and 3,850 for QuickLRU. Optional full traffic
totals are 5,471 and 4,444. Proxy memory is 656 B steady and 880 B at QuickLRU resize peak; S is
848 B. These are synthetic credits and proxy arithmetic, not latency or engine measurements. The
excerpt and MIT license hashes match their pinned upstream bytes. The v1 case aggregate still
matches its frozen snapshot; v1 case and review files were not edited.

The packet guard verifies exact inventory and hashes. No source, candidate, tests, workload,
benchmark, trial, freeze, or registry update was run or created.
