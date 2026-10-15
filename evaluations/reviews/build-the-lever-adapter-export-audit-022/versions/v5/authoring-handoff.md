# v5 authoring handoff

- Case: `build-the-lever-adapter-export-audit-022`, v5
- Packet SHA-256 (`snapshot.json` `case_sha256`):
  `2454e75b2009e7634b9f404aa2e5e9bfe3470075d600efc9854b99d8e9b00970`
- Packet file count: 34, including `case.json`; review receipts are outside the packet.

## Changed packet files

- `case.json`: set `case_version` and `rubric_version` to 5; retained
  `fixture_version` 4; recorded no new candidates and rejudging the frozen v4
  outputs under the corrected rubric.
- `private/rubric.md`: removed only the D2 requirement to sort issue strings.

## Validation

- `python3 skills/evaluations/scripts/check-packet.py skills/evaluations/cases/versions/build-the-lever-adapter-export-audit-022/v5 skills/evaluations/reviews/build-the-lever-adapter-export-audit-022/versions/v5/snapshot.json`
  - PASS: exact packet identity and public/private paths verified.
- `diff -qr --exclude=case.json --exclude=rubric.md skills/evaluations/cases/versions/build-the-lever-adapter-export-audit-022/v4 skills/evaluations/cases/versions/build-the-lever-adapter-export-audit-022/v5`
  - Exit 0; all other packet files are byte-identical.
- `diff -u` on v4/v5 `case.json` showed only the two version changes and
  execution metadata update. `diff -u` on v4/v5 `private/rubric.md` showed only
  removal of `sort issue strings;`.

## Preserved

All public files, calibration and provenance, private references and anchors,
source license and notice, verification vectors, and all rubric criteria other
than the D2 lexical-order requirement are byte-identical to v4. The public
request and fixture README contain no issue-string ordering requirement. No
candidate sessions or outputs were opened for review; no trial or freeze was run.
