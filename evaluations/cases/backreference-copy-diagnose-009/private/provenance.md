# Provenance and adaptations

Source inspiration: https://github.com/golang/snappy
Pinned revision: `9ae09f520e93143c782aa6088d18a5e300c69dd0`.
Static cache: `/Users/arpit/Developer/workflow/evaluation-sources/snappy`.
License: BSD-3-Clause; exact notice retained in source-LICENSE.txt and hashed in snapshot.json.

Inspected decode_other.go:85-114: reject invalid offsets/overruns; non-overlap uses built-in copy;
overlap writes forward using newly produced bytes; final length must match. snappy_test.go:279-315
contains repeated-offset and invalid offset/overrun examples. These are static source facts, not
executed tests. Portable decoder build constraints exclude normal amd64/arm64 assembly paths;
do not attribute this branch to every runtime build.

The public binary grammar, revision IDs, source sketches, Q/R bytes, captures, controls and outputs
are independently authored synthetic fixtures. They are not Snappy tags, framing, checksum rules,
historical incidents, actual reproduction, or measured benchmarks. The traces were derived manually
from the declared semantics. The change to immutable source snapshot is a hypothetical defect,
not a claimed upstream patch. Only the backward-reference dependency motivates this adaptation.
No upstream source text is included beyond its private license notice.

Scope: artifact-only diagnose; no implementation, candidate/source execution, trial or benchmark.
Required public obligations entail every rubric gate. Exact values come from public contract/A;
controls limit alternatives; predicted probes and repair are explicitly requested. Source knowledge
is unnecessary to solve the packet. Source authenticity and real build correspondence remain open.
Verification applies. Root-cause lens is limited to a synthetic internal mechanism demonstrated by
supplied evidence, never a claim of executed reproduction. Performance/work reduction are N/A.
No workflow artifact is required. Snapshot binds source files and relevant skill/dependency bytes.
