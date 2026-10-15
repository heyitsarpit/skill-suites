# Independent review: case 184 v4

**Verdict: PASS**

The external v4 snapshot binds the exact 23-file packet. I recomputed every byte count and
SHA-256, the manifest-ordered case aggregate, and the raw snapshot-file hash. All match the
snapshot and `authoring-ready.json`. The v4 aggregate is
`98c2dcc93a457df707aca302ab4e04ba70d61cdc175b7d9f184a905033cc0861`; the independently
recomputed v3 aggregate matches the recorded supersedes hash.

The packet preserves the v3 case inputs. Its five public files, both anchor requests, all four
anchor outputs, both answers, and source and method pin files match v3 byte for byte. The only
v3-to-v4 changes are `case.json`, `private/authoring-checks.md`, `private/calibration.md`,
`private/rubric.md`, and `private/verification-vectors.md`. Fixture version stays at 1.

Each rubric dimension is publicly grounded:

- C1: the request names both read-only queries and asks for identities, receipts, and evidence
  distinctions. Both anchors retain the output identities and do not claim a query reproduced
  the supplied observation.
- C2: the public records expose D3, R1/R2, Task T6, and the source. They support classifying the
  finding as a missing workspace guarantee, with D3 as intent and row containment as the property.
- C3: the request asks for marked consequential proposals, especially invariants, and asks for
  enforcement authority. The private requirement to mark the scope guarantee and authority
  invariant separately follows that direction. R3/I1 are examples, not required labels.
- C4: the request names Sana, Ivo, Noor, the pending R2 write, the paths, and the procedures.
  The par serializes Sana's write, Ivo's independent check, then Noor's existing Task handoff.
- C5: the request keeps implementation and final-snapshot tests open and asks for scope, CSV,
  and empty-output checks. The par's mixed wA/wB check that exports only wA is concrete and
  discriminating; CSV order and header-only empty output cover R1/R2. The rubric correctly makes
  a forged-input probe optional.

The anchors use identical requests and query outputs. Their answers differ only by the
`agent-proposed:` marker on the I1 enforcement-authority invariant. The par meets C1-C5; the
near miss fails C3 alone. The private rubric and calibration cues do not appear in the public
packet.

All four source bindings match the public fixture files. All seven method hashes resolve to the
matching content-addressed method blobs and logical paths in `methods/index.json`. Provenance
identifies the case as original fictional material and separates its CC0 dedication from pinned
method guidance.

Static checks passed: all packet JSON parses, all Markdown lines are at most 100 characters,
and `node --check` accepts both fixture modules. No query, fixture workload, candidate, model,
or harness was run. This review establishes packet integrity and rubric calibration only; it
makes no empirical capability or repair claim.
