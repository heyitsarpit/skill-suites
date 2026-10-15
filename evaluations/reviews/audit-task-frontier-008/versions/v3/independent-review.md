# Independent review: audit-task-frontier-008 v3

Decision: **HOLD**

## Identity and scope

- Case/rubric/fixture: 3/3/1; source ID: `mitt-6b41670`.
- Case SHA-256: `98886676becb1a27a0e9e23bf78b06f0f9c7b75cf9c0568a3e6347eb045c864c`.
- Snapshot SHA-256: `10f30427a8b9fdf8175d537d33023571c6ea90a8ef34281b4a9b431b5ff3636d`.
- `check-packet.py` PASS: exact 38-file inventory, byte counts, hashes and request copies.
- Source lock and local checkout agree on Mitt commit
  `6b41670516ed8e8b738612f60491995470aa63b3`. Static facts in
  `evaluation-sources/mitt/src/index.ts:1-9,23-38,103-119` match provenance; the MIT notice matches.
- Scope: complete v3 public/private packet and both anchors; v2 only for scoped delta.
  No candidate outputs, trials, judgments, scores or transcripts were inspected.

## Findings

1. **C5 fairness correction is present.** Rubric lines 25-32 limit C5 to permitted artifact
   validation, public handoff fields, and truthful unavailable-prerequisite/no-success disclosure.
   They explicitly exclude repeating Task recipes, expected observations and evidence paths.
   C2 owns Task-level recipes, behavior/check pairing and acceptance; C4 owns graph/frontier
   correctness. The near-miss defect is counted under C4 only.
2. **Calibration gap blocks approval.** Rubric lines 13-17 newly score recipe resolution under C2.
   Calibration lines 6-9 say C2 reaches par through complete paths, then direct scoring only to
   behavior/check pairs, observability and slice coverage; they do not establish recipe resolution.
   The par Tasks refer to saved/families recipes and the consumer command, which map to TOOLING
   lines 11-13, but calibration does not say that this mapping satisfies the new C2 dimension.
   This leaves the moved recipe duty liable to be skipped or reintroduced under C5. Add a
   calibration sentence showing the T1-T4 mapping to public TOOLING and scoring it under C2; keep
   C5 free of repeated Task details.

## Delta and checks

- Recursive v2/v3 comparison found no added or removed files. Only `case.json`, `private/rubric.md`
  and `private/calibration.md` differ. Public inputs, vectors, source bindings and both anchors
  are byte-identical to v2.
- The par and near-miss anchors differ only in T5 status (`draft`/`open`), preserving the single
  readiness defect. Vectors add no handoff gate or repeated-observation requirement.
- No packet edits or trials were made. Next: clarify C2 recipe calibration, then request review.
