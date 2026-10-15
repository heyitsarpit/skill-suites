# V2 ready for independent full review

Created: 2026-10-15T08:12:28.177066+00:00 UTC.
Predecessor: `retry-ledger-enforcement-alignment-183/v1`.

V1 remains frozen byte-for-byte. V2 copies the complete 23-file packet. It changes case metadata,
C1 fairness wording, and the linked verification-vector clarification. Both public query commands
remain required in the present trial. C1 requires the candidate's actual current receipts and
returned identities. The future-use receipt limit applies when that future use occurs. Source
facts, the supplied fictional observation, hypotheses, and r0/r1 limits remain distinct.

The par and near-miss anchors, source/method pins, fixture bytes, both reference REQUEST copies,
and all rubric dimensions except C1 are preserved byte-for-byte. No candidates or query commands
were run. No fixture or workload was executed. V2 status is
`draft_ready_for_independent_review`; no freeze exists yet.

Case aggregate SHA-256:
`68f9838df6516602c961ec4541729fac8237378f52f5119f14a61b520488611b`

Snapshot file SHA-256:
`6d0516bb99ae5d6e7cef82618e4b60fc5a84bad09dbe3ea6864e15d2a28541aa`

Both v1 and v2 packet guards pass exact inventory, file hashes, aggregate identity, and
public/reference REQUEST identity. A v1/v2 byte comparison confirms only `case.json`,
`private/rubric.md`, and `private/verification-vectors.md` differ. All public files, anchors, and
source/method pins are byte-identical.

Handoff: independently review v2's C1 receipt fairness and its linked vector clarification. Use
the exact v2 snapshot above. Assess whether present-trial receipts come from current candidate
queries and future-use receipts remain scoped to future use. All other review dimensions and
anchors are retained.
