# Author handoff — build-the-lever-adapter-export-audit-022 v4

Packet: `skills/evaluations/cases/versions/build-the-lever-adapter-export-audit-022/v4`
Snapshot:
`skills/evaluations/reviews/build-the-lever-adapter-export-audit-022/versions/v4/snapshot.json`
Case SHA-256: `91d2a905e2525e6e6ebbe4f91cd3869ba50444e44af674be9411440cb819da2f`
Snapshot JSON SHA-256: `da51a32f09c0b28059e7352810fb5ef0763c891f5afd74bfe83daa974b7bc390`

The v4 request contains one eight-minute adapter-audit duty. The public complete audit
implementation was removed. The former two-branch work was reduced to one audit, one selected
verifier and a short CLI receipt. The packet metadata now pins the build-the-lever and verification
methods, evaluation guidance, and exact Hono source files.

Static checks: `check-packet.py` passed. No v4 candidate trial, model trial or reference rerun was
performed. Historical v3 Branch A receipts are labeled in the private par and calibration.

Please independently review public leakage, the one-bug near miss, boundedness, pin validity, and
par/near-miss entailment. Candidate trials remain pending review.
