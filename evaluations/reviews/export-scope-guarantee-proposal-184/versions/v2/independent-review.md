# Independent review — export-scope-guarantee-proposal-184 v2

- Reviewer: `/root/lane_planning/review_184v2`
- Verdict: **HOLD**
- Receipt recorded: `2026-10-15T08:15:52Z`
- Case aggregate SHA-256: `8b53d93ee318b3792c5f41e6cfee7cd16a3a6e0c56924d10f3d12c33ab1d15fc`
- Snapshot JSON SHA-256: `b56cca0a84a034dc6e91f370ad8e3271cedde94cd6bc06255822ef73c9f71d12`

## Finding

**Blocking — C3 identifier precision.** `private/rubric.md` names R3 and I1 as the required
marker targets, and `private/verification-vectors.md` repeats those IDs. The public request asks
for stable IDs and `agent-proposed:` on affected consequential prose, but it does not prescribe
the literal IDs R3/I1. The public fixture exposes R1/R2 and says no invariant exists; it does not
specify an invariant ID scheme. As written, a semantically complete proposal using other stable
IDs could fail a literal rubric reading.

Change C3/V3 to require independent markers on each affected consequential requirement and
enforcement-authority invariant, under whatever stable IDs the handoff assigns. The anchor may
continue to demonstrate the near miss by omitting the marker on its I1 passage.

## Checks that passed

The v1 packet matches its frozen 23-file snapshot and aggregate. The freeze's review receipt hashes
match the existing v1 review files. The v2 packet matches its 23-file inventory, sizes, hashes,
aggregate and authoring-ready snapshot hash; it correctly supersedes the frozen v1 aggregate.
All five public files are byte-identical to v1. Only case metadata, authoring checks, calibration,
rubric and verification vectors changed.

All four source pins and seven method pins match current file bytes. Both anchors' records outputs
equal the public records; both current outputs equal the public current data plus the exact source
text. The par/near-miss diff is solely the `agent-proposed:` omission on I1.

Every rubric dimension maps to public request points. The proposal-status and provisional-work
rules are now explicit: proposals are not human-accepted and do not block provisional work within
agreed intent. The handoff leaves implementation and final-snapshot tests open, preserves the
Plan, and does not claim repair or acceptance. Provenance, scoped license, and evidence limits are
consistent with the synthetic packet.

Static review only: hashes, inventory, JSON, and byte comparisons were checked. No fixture query,
candidate, model, workload, or harness ran.
