# v6 authoring handoff

- Case: `build-the-lever-adapter-export-audit-022`, v6
- Packet SHA-256 (`snapshot.json` `case_sha256`):
  `1b3a5dfec1ec02515a54228874f60d6d7f0e66df1c03d6b123bee07246064fdc`
- Packet file count: 34, including `case.json`; review receipts are outside the packet.

## Changes

- `case.json`: set case and rubric versions to 6; retained fixture version 4. Recorded frozen v4
  output rejudgment under the corrected rubric and no new candidates.
- `public/request.md`: corrected the README reference. It now says there is no prescribed report
  schema or order, and asks for semantic comparison. Both private reference requests match it.
- `private/rubric.md`, `private/calibration.md` and `private/verification-vectors.md`: removed
  unsupported report-shape, output-order and sorted-string gates. Retained required findings,
  correct adapter association, fixture input order as a fact, version handling, independent kind
  and target findings, clean and dual-defect checks, hand evidence and input preservation.
- Both anchor answers and verifiers: marked the reference JSON representation as an example only;
  verifier comparisons normalize row and finding order.

## Validation

- Packet checker command:

  ```sh
  python3 skills/evaluations/scripts/check-packet.py \
    skills/evaluations/cases/versions/build-the-lever-adapter-export-audit-022/v6 \
    skills/evaluations/reviews/build-the-lever-adapter-export-audit-022/versions/v6/snapshot.json
  ```

  PASS: exact packet identity and public/private paths verified.
- The recursive v5/v6 byte comparison excluded only the intended metadata, prose, mirrored
  requests, anchor answers and verifiers. Exit 0; fixture, provenance, source license and notice,
  reference data and audit examples remain byte-identical.
- No candidate outputs, judgments, scores or transcripts were inspected. No trial or freeze was
  run. No registries, coverage files or installed skills were edited. No commit was made.
