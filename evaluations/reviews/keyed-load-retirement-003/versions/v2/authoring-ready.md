# V2 ready for independent review

Case: `keyed-load-retirement-003`, case 2, rubric 1, fixture 2. No freeze was created.
V1's frozen packet and review receipts remain unchanged. The v2 packet is a complete copy.

Only these copied files changed:
- `case.json`: case version 2 and fixture version 2; rubric version stays 1.
- `private/calibration.md`: rates only publication/retirement below in the near miss.
- `private/reference/near-miss/internal/metadata/KeyedLoads.spec.txt`: one close-before-delete
  ordering miss. A waiter may return while the old entry remains mapped. Deletion still occurs
  under the Group mutex, so later same-key callers install fresh work and no result cache remains.

The par answer, public request, near-miss request, source provenance/license/notice, rubric,
and vectors are byte-identical to v1. The unchanged rubric keeps its exact criteria; calibration
maps only criterion 2 below, with criteria 1, 3, 4, and 5 at par. Resource accounting includes
registered flights, completed flights still held by participants, key/result payloads, and waiters.

Static evidence: v1 `check-packet.py` PASS. The v2 packet guard is recorded after snapshot
materialization. Both exact temporary anchors pass `workflow check` and `workflow format --check`.
No source/product tests, implementation, loader execution, model trial, or benchmark ran.
The allowed checks establish packet identity and Spec syntax/format only.

Review note: `private/provenance.md` retains the inherited text “Case/rubric/fixture 1.”
It was left unchanged to preserve the source provenance. Confirm its historical meaning in review.

Case aggregate SHA-256: `b44870c711a82c55c6723b571c962b1a296cb9ceddafaa0dae580ebe61957c4d`
Snapshot file SHA-256: `aba34c244b077e420c707dad27c11fe47916b6084d90227fbadc562410977629`
Snapshot: `skills/evaluations/reviews/keyed-load-retirement-003/versions/v2/snapshot.json`
