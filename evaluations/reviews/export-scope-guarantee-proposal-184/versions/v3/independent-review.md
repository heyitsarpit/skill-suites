# Independent review: case 184 v3

**Verdict: PASS**

The v3 packet has the exact 23-file manifest inventory. Every listed file's byte count and
SHA-256 matches. I recomputed the case aggregate from each manifest-ordered relative path,
NUL byte, file bytes, and trailing NUL; the result matches the snapshot and author handoff.
The snapshot file SHA-256 also matches `authoring-ready.json`.

The public request supports all five rubric dimensions. The public fixture supplies D3, R1/R2,
T6, the pending Sana write, the independent Ivo check, the Noor route, and the fictional finding.
The only stable Spec IDs already present are R1 and R2. New proposal IDs are assigned by the
respondent; the private examples use R3 and I1, but the rubric explicitly does not require those
literal labels.

C3/V3's marker rule is fair. The public request asks for markers on affected consequential
prose, especially invariants, and asks for stable IDs in the handoff. Marking the separately
proposed scope requirement and enforcement-authority invariant satisfies that request. The
rubric leaves ID labels open and keeps routine detail and Task evidence unmarked. The par and
near-miss inputs are byte-identical, and their answers differ only by the `agent-proposed:`
marker on the I1 authority invariant.

Grounding, source intent, containment and enforcement authority, owner serialization, preservation
of D3/R1/R2, proposal status, provisional work, evidence limits, and open checks all have rubric
coverage. The par and near miss calibrate only prose quality; no empirical capability claim is
made. Provenance identifies original synthetic content and the public fixture's pinned hashes.
The CC0 notice excludes pre-existing method guidance. Public files do not expose private scoring
or anchor distinctions. All Markdown lines are at most 100 characters; all JSON parses.

The task remains bounded to a handoff. Implementation, final-snapshot tests, and acceptance stay
open. This review ran no fixture queries, workloads, candidates, or harness.

The v3 aggregate differs from the recorded v2 aggregate, so some case bytes changed. The authoring
record identifies version/rubric updates and the marker clarification; it says the five public
files, both reference requests, and source/method pins are unchanged. I did not read v2, so this is
not a file-by-file predecessor diff.

- Case aggregate: `f6f7709abf4e4c195bc4b6b6b7e1a4003893f0484263779c6325aea13593c6df`
- Snapshot file SHA-256: `58b80b9d5ce3551dbe18708f53f79cb354b851b645bead0479f33244fad3ef2e`
- Superseded v2 aggregate: `8b53d93ee318b3792c5f41e6cfee7cd16a3a6e0c56924d10f3d12c33ab1d15fc`
