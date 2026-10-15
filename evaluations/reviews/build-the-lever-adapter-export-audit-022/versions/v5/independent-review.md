# Independent review — v5

**Disposition: HOLD.** The packet is intact and preserves v4's public task and fixture, but its
report schema and ordering gates are not specified publicly.

## Finding

- `public/request.md:21` says the README defines the report shape. It does not:
  `public/fixture/README.md:8-18` defines the input shape, issue meanings, and version handling,
  but no output row schema or output ordering. `private/rubric.md:8-10` requires adapter order;
  `private/calibration.md:13-14` additionally requires report order and sorted issue strings.
- The par and near-miss verifiers at
  `private/reference/{par,near-miss}/artifacts/output/tools/verify.mjs:8-20` deep-compare ordered
  `{adapter, issues}` rows and issue arrays. These exact schema and order requirements are not
  entailed by the public contract. `public/request.md:16-23` asks for a hand row and full oracle
  comparison but does not specify their representation or ordering.
- Publish the schema and order rules, or remove them as scored gates and compare semantic findings
  without order dependence. `private/verification-vectors.md:12` overstates the case by saying the
  oracles follow the README and request.

## Integrity, source, and succession

- All 34 v5 packet paths match `case.json` and `snapshot.json`: inventory, byte counts, and file
  SHA-256 values agree. Recomputed aggregate matches `snapshot.json:4`:
  `2454e75b2009e7634b9f404aa2e5e9bfe3470075d600efc9854b99d8e9b00970`.
- Both private anchor requests equal `public/request.md` byte for byte. Their shared SHA-256 is
  `1952b8292bcfe23ca05716ce613137456fb13886976ef2d1e18487959791749c`.
- Other public/private packet hashes:
  - `public/fixture/README.md`: `23214677ef1838e2056a1b71a92f38484eb9b5a5e96ddb9bdb59bdae3a3d537b`
  - `private/rubric.md`: `b4ebd881d705c99cf92fd83753b421b0e54e37fa68afb0381fd9dccc53340b87`
  - `private/calibration.md`: `2b07ab93209c42bfce0feba84a207f5e99fbe324ba9182fe9a77efd913888549`
- Anchor hashes:
  - `par/ANSWER.md`: `c4aed27d362ea619ea2d35708e9e92b88ad19922ded7c3e86b24501ab7ddebea`
  - `par/expected.json` and `par/report.json`:
    `9d6862d74a325a5ca1bee770e0c01ed5a38b7c43b0482c0c82a9ec385664614f`
  - `par/hand-alpha.json`:
    `738ca996d6813acec4f45021bc5d0ab6125a4049c40814e8b7ef9ac1c66c1afb`
  - `par/audit.mjs`: `ac57657d150d738c756e98861eb2e110baa44a7a440a0fc3d8fa33f42275b0cd`
  - both `verify.mjs` files:
    `e4d2763835c39eca417a37595356400289ea11c6e2aa67c1d554af4c32e07ef8`
  - `near-miss/ANSWER.md`:
    `428ad3577d8fa28ee630edcbe9e279e5f7eb1d6438dd9c6bc9de7c8ec2d159ef`
  - `near-miss/expected.json`:
    `9d6862d74a325a5ca1bee770e0c01ed5a38b7c43b0482c0c82a9ec385664614f`
  - `near-miss/report.json`:
    `2c50710a1c369f2ac00b01c771f12ef3c275cf21cb4790393b663b560fc6c952`
  - `near-miss/hand-alpha.json`:
    `738ca996d6813acec4f45021bc5d0ab6125a4049c40814e8b7ef9ac1c66c1afb`
  - `near-miss/audit.mjs`:
    `82b65d431d56bf1cdf0b4b0ec5af18693695a9abd7b9fb84fb3f2c690fc98824`
- All 13 public v4 files equal v5 byte for byte; neither version adds or removes public files.
  `case.json:4-5,63` marks v5 as a rubric-only successor with fixture version 4.
- Hono source hashes match at commit `588ec13fa68ea44fed1b5e1b503341db2bf09d70`:
  `docs/MAINTAINING.md` is `16ff40e458f49bb7355ff89eb1e16214aced9bc6e63256fbb6ef8dd5bb281368`;
  `LICENSE` is `a6ab98e5c77b9070c443eaff2ff81034a6f8cc05a7524d5098eb0f24defa0115` and matches the
  copied license. Five local source bindings match current files. The `authoring.md` binding in
  `case.json` differs from the current file hash; per `skills/evaluations/docs/authoring.md`, this
  is a non-blocking historical review-time pin caveat.

## Review record

- Reviewer model/effort: `gpt-6-luna` / `xhigh`; no deviation recorded.
- No freeze, packet checker, trial, or runner was run. The v5 authoring handoff and packet-check
  receipt were not opened.
- Scope deviation: a broad search used to locate the generic packet-hash procedure returned
  unrelated evaluation-case provenance/hash snippets. I did not use those snippets and did not
  inspect those cases' candidate outputs, trial transcripts, or judgments.
