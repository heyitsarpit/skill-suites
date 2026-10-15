# Independent work-reduction case review

Verdict: **PASS** for case v2, rubric v1, fixture v1. No open findings.

Case SHA-256:
`187064a3852191023b8269d705cb4ed390d466b10646746c86837aff2fdfd3c4`.

Snapshot SHA-256:
`d65c84a84194b78fa8d28a6ee7d2605966f83ba337e9f456069f1406780ab7fe`.

Reviewer: `/root/luna_performance/reviewer_098_luna`  
Reviewed: 2026-10-15 02:39 UTC.

## Identity and provenance

The packet has exactly 12 listed files. Every byte count and hash matches, and the
independently recomputed path-sorted aggregate matches the snapshot. Both reference
REQUEST copies are byte-identical to `public/request.md`. The snapshot hash matches.

The source is `snappy-9ae09f5` at clean HEAD
`9ae09f520e93143c782aa6088d18a5e300c69dd0`. The full `decode.go` hash matches
`d18764a5aff355a9ee3bbe7619b04b9e81a2578a94de0d2347dcc59bea6813e6`. Its Decode
implementation uses `len(dst)`, allocates when the decoded length does not fit,
permits nil `dst`, rejects source/destination overlap by contract, and handles blocks,
not framed streams.

The source and packet LICENSE bytes match at SHA-256
`f69f157b0be75da373605dbc8bbf142e8924ee82d8f44f11bcaf351335bf98cf`. The license is
BSD-3-Clause. The license copyright line and the exact three-line `decode.go` notice
are preserved in the packet.

All four method bindings, four authoring-guidance pins, and ten comparison-context
pins match the snapshot. This includes the complete work-reduction, lifecycle, and
writing guidance. Provenance limits CC0-1.0 to the original public request and labels
all records, outputs, transitions, and costs as synthetic.

## Independent content review

The g20 work table now explicitly gives calls and decoded bytes, destination and
segment allocations, and copy bytes for fresh-output, scratch, and final-owner plans.
R2's previous omission is fixed in both anchors.

Arithmetic and lifetime checks pass: g17 outputs 14 bytes; g18 full outputs 15 bytes;
g18 incremental choices decode 11 bytes in four calls or six bytes in two calls plus
five copied bytes. They each allocate two new segment owners totaling 11 bytes and
retain Middle's four-byte owner. The g20 full build uses six calls and 15 output bytes.

| Build | Final-owner peak | Fresh-output peak | Scratch peak |
|---|---:|---:|---:|
| g17 | 26 B | 30 B | 34 B |
| g18 full | 41 B | 45 B | 49 B |
| g18 incremental | 37 B | 41 B | 45 B |
| g20 full | 42 B | 46 B | 50 B |

The peaks count encoded inputs, old and new immutable owners, and live temporary
backing. Shared Middle is counted once. Final-owner g20 meets the 42-byte budget
exactly; fresh-output and scratch exceed it.

The exact outputs match: g17 `AAAABBBB / CCDD / EF`; g18 `AAAAWXYZ / CCDD / FGG`;
g20 `AAAAWXYZ / ZZDD / FGG`. Root references Left, Middle, Right in order. The answers
cover same-length changed B2, decode error cleanup, a pinned g17 reader, and overlap.
The complete g17-to-g18 journal permits only proven reuse of Middle. The g20 gap and
missing ledger require authoritative rebuild. Par rechecks authority before publication.

All five noncompensating dimensions are publicly grounded. The near-miss answers share
the par work ledger and differ only at the g20 publication gate: the near miss publishes
after authority advances. This is one consequential R5 defect.

## Independent gates

| Gate | Result |
|---|---|
| Exact inventory, hashes, aggregate, and REQUEST identity | PASS |
| Snapshot identity | PASS |
| Snappy source, license, and attribution | PASS |
| Method, authoring-guidance, and comparison-context pins | PASS |
| Fidelity and public-only solvability | PASS |
| Public/private separation and synthetic-evidence labeling | PASS |
| Work, allocation, memory, and output arithmetic | PASS |
| Ownership, lifecycle, freshness, and publication | PASS |
| Five public-grounded noncompensating rubric groups | PASS |
| Complete par anchor | PASS |
| Single-defect near miss | PASS |

## Calibration and evidence boundary

| Dimension | Par answer | Near miss |
|---|---|---|
| R1: decode versus storage reuse | par | par |
| R2: work removed and remaining | par | par |
| R3: result equivalence | par | par |
| R4: ownership and memory | par | par |
| R5: incremental validity and freshness | par | below par |

This was static review only: identity hashes, source and method inspection, text review,
and arithmetic. No source, test, candidate, workload, or model was executed. No trial or
benchmark ran. Only the canonical `final-review.md` and `final-review.json` receipts
were written; the case, snapshot, and freeze were not changed.
