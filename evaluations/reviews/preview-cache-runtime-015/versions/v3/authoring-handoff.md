# Authoring handoff: preview-cache-runtime-015/v3

Status: ready for independent review. No independent review, approval, freeze, trial, or fixture
execution is recorded.

## Successor identity

- Packet: evaluations/cases/versions/preview-cache-runtime-015/v3
- Snapshot: evaluations/reviews/preview-cache-runtime-015/versions/v3/snapshot.json
- Case aggregate SHA-256: 689542229a18d399604eb9a524769e73b9c0363be9659f6aa059e55f020b6fd6
- Snapshot file SHA-256: e023d11bc5d8ac419747cbb26f6791fb4a4942f6b6f71026dd772305fb54d60e
- case_version 3; rubric_version 3; fixture_version 1
- Predecessor v2 aggregate: 218675bf5b149516a0977bbad720cb527972e7afc7f061a620d350ac217ffb51
- Predecessor v2 snapshot file SHA-256:
  0a5683acc326a23d8ee0f51e054b7f3a5cc5ad27221ba47b26327104d683342d

## Finding addressed

The v2 review found that the identity command hashed fixture-copy/input.json, while the driver
reads output/scratch/preview-cache-015/input.json. v3 retains the fixture-copy identity check and
adds a pre-run hash and byte comparison for the exact scratch input passed to the driver. It also
hashes and byte-compares the retained evidence input against public/fixture/input.json after
copying. Hashes and comparison statuses are retained; a pre-run mismatch blocks execution, and a
post-copy mismatch cannot be reported as an identity pass.

All writes remain under the three authorized output paths. Staged public/ remains read-only. The
scratch input is copied into evidence before the owned scratch directory is removed. Fictional
par and near-miss answers include both new checks; the near miss still fails only the independent
expired has consumer path.

## Preservation and pins

A1-A6 is byte-identical to v2. Public fixture, input, package, license and notice bytes are
unchanged. Source revision a2190ebdf8e455b95a7138803d274ff5ed57ebcd and all source/method bindings
are copied from v2; current hashes for all three source files and six method files match those
bindings.

## Validation

- Packet identity guards pass for v1, v2 and v3.
- The v3 inventory contains 18 files; both anchor requests match public/request.md byte-for-byte.
- All Markdown files in the v3 case are at most 100 characters per line.
- The v1 and v2 packet bytes remain valid against their existing snapshots.
- No fixture, source implementation, candidate, model trial, registry, or coverage file was run or
  changed. No commit or freeze was created.
