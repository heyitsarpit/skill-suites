# Author handoff — build-the-lever-spec-reference-audit-024 v4

Packet: `skills/evaluations/cases/versions/build-the-lever-spec-reference-audit-024/v4`
Snapshot:
`skills/evaluations/reviews/build-the-lever-spec-reference-audit-024/versions/v4/snapshot.json`
Case SHA-256: `3edf1d17f3db2f023e6e3c4c1989ea3350341e73e4a59a7d233ce85864b2b417`
Snapshot JSON SHA-256: `ba5aab886ddf91fb6f96926301b0ee44c738d6b23bd23d400a960196f4db9821`

The v4 request contains one eight-minute Spec fact-audit duty, a compact selected-vector verifier,
and real scoped Workflow CLI checks. The manual-edit branch and its solution-revealing process
constraints were removed. The near miss now tests file-local question resolution.

Before any candidate window, stage the launcher pinned in the packet's `case.json` through the
runner's `--shared-dir` handoff so it is available at
`context/tools/workflow-candidate.py`. Verify the staged file against SHA-256
`48bbeb2d6f081a56522e4f9274336a4c21e3bc78bdce52c45e66f69e2ebd2d7d`. Do not copy the preflight
canary helper.

Static checks: `check-packet.py` passed. The v4 packet was not executed; historical v3 Branch A
receipts and their limits are stated in the private par and provenance. No candidate or model trial
was performed.

Please independently review public entailment, selected-vector calibration, near-miss detection,
launcher staging, source pins and eight-minute scope. Candidate trials remain pending review.
