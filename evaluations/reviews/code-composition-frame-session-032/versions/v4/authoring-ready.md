# Case 032 v4 authoring handoff

Status: ready for independent review. No freeze or trial was started.

The v4 request is a 75-word design task. It removes the recursive-depth demand, prescribed
BlockCodec/ChecksumVerifier reuse, pass-through removal, per-operation analysis checklist, and
work-as-data cost decision. It asks for one failure/reset recovery trace and leaves internal layout
open. The compact current contract retains the user-visible read, EOF/error, reset, preview, and
replay outcomes, including all six prior outcome groups.

Four exact excerpts from pinned Snappy-Go `decode.go` and the original BSD-3-Clause license are
public. The product contract labels F1, typed errors, pull rules, owned snapshots, and preview/replay
as independent fixture guarantees. No source implementation was modified or run. The same six
method pins as v3 match their current skill bytes.

- Case: `skills/evaluations/cases/versions/code-composition-frame-session-032/v4`
- Case SHA-256: `f3b28c1844cdd3f2d31c0129ce7ad1afde5ee684096f89e629bbe0ce10a8dfdb`
- Inventory: 21 files (1 case manifest, 8 public, 12 private)
- Snapshot: `skills/evaluations/reviews/code-composition-frame-session-032/versions/v4/snapshot.json`
- Snapshot file SHA-256: `175329c3229c21a4e51bf6f51fb1afe49a26f91505c803277666e5d39bc5c841`

Checks passed: `check-packet.py`; exact public/private inventory and reference request copies;
source revision and clean checkout; upstream file, license, and four excerpt byte hashes; six live
method hashes; authored Markdown line lengths at most 100 columns. The par and near-miss anchors
are 430 words each and differ only on reset clearing the sticky error. No code, tests, candidates,
benchmarks, or trials ran.

Eight-minute feasibility is plausible but unproven. The candidate sees 361 words of fixture
contract plus 108 source lines and must write one short design and recovery trace. The behavior set
is still dense; a trial is needed to confirm the window.
