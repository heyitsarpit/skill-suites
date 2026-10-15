# Provenance and adaptations

Case/rubric/fixture 1. Inspected statically on 2026-10-14; no source tests or readers executed.
Source: https://github.com/golang/snappy
Commit: 9ae09f520e93143c782aa6088d18a5e300c69dd0.
License: BSD-3-Clause; exact full notice retained in source-LICENSE.txt.
Local clone: ../../evaluation-sources/snappy, relative to evaluations/.

| Source fact | Pinned path/range |
|---|---|
| Reset replaces input; clears error/indices/header state | decode.go:90-108 |
| Incomplete framing EOF maps to corruption | decode.go:111-118 |
| New header permits clean EOF; first non-identifier rejected | decode.go:121-138 |
| Raw integrity validates before buffer publication | decode.go:176-201 |
| Identifier validation and unsupported/optional types | decode.go:203-229 |
| Sticky error then fill/copy; source empty Read still fills | decode.go:236-263 |
| Reset tests cover valid, invalid and partly read sessions | snappy_test.go:1011-1046 |

The fixture independently defines two-byte headers, FR identifier, raw type 208, sum checksum,
64-byte payload cap, and no extensions/compression/ReadByte. This is not the upstream wire format.
Only one identifier per session is an adapted restriction; upstream can accept repeated identifiers.
The public empty-destination no-I/O rule is an explicit adaptation; upstream Read calls fill there.
Sticky-error precedence, logical unread invalidation, retained buffer bytes, and caller-owned input
closing retain inspected behavior. No secure erasure or old-input closing is imported.
Clean boundary EOF before an identifier is preserved; nonempty missing identifiers still corrupt.
io.ReadFull completion/error precedence is explicit in public; scripted tests are future checks.
The public 64-byte allocation/reuse and checksum work obligations use the reduced grammar.
No source code or source solution names are supplied publicly.

Correctness/composition/verification apply to session visibility and framing.
Work reduction applies
to retained storage, and resource reasoning to bounded payload state. Measured performance and
fix-root-causes are N/A: no run data or reproduced failure is supplied. No throughput claim is
graded.
