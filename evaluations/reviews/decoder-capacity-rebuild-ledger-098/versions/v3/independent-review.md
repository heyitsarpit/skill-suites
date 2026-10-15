# Independent readiness review

Verdict: **PASS** for case v3, rubric v2, fixture v1. Content is ready for the
bounded eight-minute static Luna xhigh pair after the normal freeze and exact
candidate-input/tool verification gate.

## Identity and source

`check-packet.py` returned `PASS: decoder-capacity-rebuild-ledger-098; exact
packet identity and public/private paths verified`. The v3 case aggregate is
`1db92413ffd7e97974c0ba09e44c11b0ca1f477fcfc7c5c7085e91b1af6ae886`; its
snapshot SHA-256 is `3e3b8ac7594d8b4da74b694e73e297841045b4a4490662d582a85cff987291f1`.
All source, method, and authoring-guidance pins checked against their current bytes.
The public request and both anchor REQUEST files are byte-identical.

The Snappy checkout is clean at `9ae09f520e93143c782aa6088d18a5e300c69dd0`.
The embedded header plus `decode.go` lines 50-74 match the pinned source byte-for-
byte. That complete `Decode` cross-section supplies the destination reuse, overlap,
error, and block-versus-stream facts without including unrelated implementation.
Both packet LICENSE copies match the pinned 1486-byte BSD-3-Clause license; the
source copyright header is retained in the public excerpt and private notice.
The request labels all fixture data as synthetic and keeps it distinct from source
facts (`public/request.md:7-18,52-65`; `private/provenance.md:5-35`).

The frozen v2 packet still passes its identity guard. Its case aggregate
`187064a3852191023b8269d705cb4ed390d466b10646746c86837aff2fdfd3c4` and freeze
manifest SHA-256 `f15720381ed4c5908e18604ff0edca54435625afab91d5c72070a1adfa2aea93`
match the preserved snapshot/freeze and scope record. V3 records those exact base
identities (`versions/v3/snapshot.json:78-82`). No v2 bytes were edited.

## Content and calibration

The v3 prompt preserves the synthetic inputs, oracles, ownership, error, and
publication contracts while removing v2's named fresh-output, scratch, and
final-owner recipes. The only sourced material is the narrow pinned API excerpt.
This follows the parallel-lane instruction to add a small licensed source
cross-section when fictional summaries alone would supply the answer
(`parallel-lane-protocol.md:54-64`), while respecting the older source-map rule
against redistributing excerpts outside that explicit adaptation
(`source-problem-map.md:18-24`). No work-reduction decision is preselected
(`public/request.md:52-102,118-131`).

The arithmetic and allocation categories agree across the par anchor, rubric,
calibration, and vectors (`par/ANSWER.md:13-29`; `rubric.md:14-32`;
`calibration.md:18-37`; `verification-vectors.md:20-29`):

- g18 full: 6 calls / 15 decoded bytes, 0 copied bytes, 0 temporary destinations,
  3 new segments / 15 bytes, peak 12 + 14 + 15 = 41 bytes.
- g18 incremental: 2 calls / 6 decoded bytes, 5 copied bytes, 0 temporary
  destinations, 2 new segments / 11 bytes, peak 12 + 14 + 11 = 37 bytes.
- g20 full: 6 calls / 15 decoded bytes, 0 copied bytes, 0 temporary destinations,
  3 new segments / 15 bytes, peak 12 + 15 + 15 = 42 bytes.

The exact generation values and root order are correct. Shared Middle is counted
once; the 12-byte current inputs and pinned old generation are included. The
par/near-miss diff changes only the publication sentence. The par rechecks authority;
the near miss publishes after authority advances and fails only R5
(`par/ANSWER.md:39-47`; `near-miss/ANSWER.md:39-47`; `calibration.md:39-46`).
The five noncompensating rubric groups map to public obligations, and the rubric
accepts alternative plans when their own ledger and contract are valid
(`rubric.md:3-5,7-40`).

The duty is one substantive work-reduction decision memo, not a composite workflow.
It is static, requests no tools or implementation, and caps output at 500 words.
The anchors are 471 and 475 words. The arithmetic and scope are plausible within
eight minutes; no trial was run, so this is a static feasibility judgment, not
observed timing evidence.

## Nonblocking handoff note

`versions/v3/authoring-ready.md:41` has a typo in the `decode.go` SHA-256: it omits
one `e` from `...a9ee3bbe...`. The source file hash, v3 snapshot, and packet identity
are correct. Correct the handoff note before relying on that line; this does not
block the packet verdict.

Static review only. No source execution, tests, candidate, model, workload, trial,
or benchmark ran. No case, frozen-v2, source, method, scope, or freeze bytes were
changed by this review.
