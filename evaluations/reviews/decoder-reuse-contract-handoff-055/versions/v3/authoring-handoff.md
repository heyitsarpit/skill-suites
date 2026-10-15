# v3 authoring handoff

Status: Draft for independent review. No trial or freeze was started.

Case: `skills/evaluations/cases/versions/decoder-reuse-contract-handoff-055/v3`
Receipts: `skills/evaluations/reviews/decoder-reuse-contract-handoff-055/versions/v3`

## Repairs and scope

- The case contains exactly 9 public and 27 private manifest entries, plus `case.json`.
- The authoring handoff is outside the case input directory.
- Both private `REQUEST.md` files byte-match `public/request.md`.
- Par and near-miss anchors were rebuilt against the v3 public Plan, interface note, and tooling.
- The rubric accepts justified task boundaries because caller sources are absent from the fixture.
  It does not treat graph readiness as proof of resource independence.
- The near miss adds one wrong instruction: route framed stream bytes to block Decode.
- Existing T1 priority and ID, done T0, unrelated T99, active Plan and Epic, and P1-only authority
  are preserved. Product Go checks remain future work.
- The public request and Plan are byte-identical to v2. The public P1 Task changed only through
  canonical formatter alignment.
- The stale v2 authoring-guidance pin is historical review metadata, not an active method binding.
  Current active method pins match the checked workspace bytes.

## Validation

- `python3 evaluations/scripts/check-packet.py <case> <snapshot.json>` passed for 37 files.
- Workflow CLI v0.1.0 recorded 28 commands; all exited 0. The receipt includes format, check,
  tree, task JSON, ready/blocked, readiness explanation, and next-Task queries for all roots.
- Initial formatting normalized one public P1 file. The par and near-miss Task files needed no
  formatting changes. Final format checks passed for all roots.
- Markdown line audit covers this case and handoff. Every line is at most 100 characters.
- Product Go commands, model trials, and freeze steps were not run.

## Identity

The packet aggregate is SHA-256 over sorted relative paths and file bytes, using the checker rule.

- `case_sha256`: `a4695e82fcb591bf051431b3284e578d26f44afb294b8e68ad530a4539ed785d`
- `case.json`: `335ad4db736c58eba23a1f54c8afb93411cc487004bcef726549dee18f4b4d08`
- `public/request.md`: `e4dcc7911a4f6016d2ff34bd1214584c102101218116404549ebec29e4e4228d`
- `public Plan`: `207663c4f9a985192175fa1a7e64b8af5f6f6cd00b1314f38cde84d0505ddfc8`
- `public P1.task`: `5d3c3a5d3ef4a1f173ae25029bd36ae9c6b66fe81187f96ad24e85062e8cdee8`
- `private/rubric.md`: `0679dd017c1a61c8141b03904237e1211d46009595bfe9c483a128a861fe717a`
- `par P1.task`: `c5ea9b49bc27507e5b015f53a810873dca3a42855cb98feb9506ea24e6cf3cd3`
- `near-miss P1.task`: `5b75cc0d887bdc1743907dfaa0e925358eefe3a274b094ce8590fe338756c959`

Full per-file hashes are in `snapshot.json`. Exact CLI argv and output are in
`artifact-checks.json`.
The pinned upstream source mirror is present and matches its recorded hash; the v2 review
verified the source and license pins. The local private license
copy matches its recorded SHA-256.

Outstanding gate: independent v3 review. No authoring blocker remains identified.
