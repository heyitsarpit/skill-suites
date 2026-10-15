# Authoring handoff

Status: Ready for independent review; not independently reviewed or frozen.
Case: decoder-capacity-rebuild-ledger-098.
Path: skills/evaluations/cases/versions/decoder-capacity-rebuild-ledger-098/v3/.
Versions: case 3, rubric 2, fixture 1.

## Scope and repair

The public duty is one g17-to-g18 work-reduction decision, a full g18 comparison,
and a g20 journal-gap fallback. The candidate returns a memo under 500 words.
It is static and scoped to an eight-minute candidate window.

The public request keeps the source and synthetic contracts, input/output vectors,
reader lifetime, errors, freshness gate, and 42-byte memory bound. It no longer names
destination plan types or preselects the incremental procedure.
The rubric scores only public obligations and accepts valid alternative reductions.
The par and near-miss anchors use the same request. They fit the output limit and differ
only in the near miss publishing after authority changes; that fails R5.

## Source-scope note for reviewer

The source-problem map states a general rule against verbatim source excerpts. The
parallel-lane protocol explicitly requests a narrow licensed cross-section, so this
successor follows that specific instruction. The public packet includes only the source
header and decode.go lines 50-74, plus the exact BSD-3-Clause license and attribution.
Please confirm the excerpt is the minimum needed. Do not treat a licensed excerpt alone
as a solution leak.

## Identity and pins

Case aggregate SHA-256:
1db92413ffd7e97974c0ba09e44c11b0ca1f477fcfc7c5c7085e91b1af6ae886.
Snapshot: skills/evaluations/reviews/decoder-capacity-rebuild-ledger-098/versions/v3/snapshot.json.
Snapshot SHA-256:
3e3b8ac7594d8b4da74b694e73e297841045b4a4490662d582a85cff987291f1.

Source: snappy-9ae09f5 at
9ae09f520e93143c782aa6088d18a5e300c69dd0. The local source checkout was clean.
decode.go SHA-256:
d18764a5aff355a9ee3bbe7619b04b9e81a2578a94de0d2347dcc59bea6813e6.
LICENSE: BSD-3-Clause; exact license SHA-256:
f69f157b0be75da373605dbc8bbf142e8924ee82d8f44f11bcaf351335bf98cf.
The public source excerpt is limited to lines 50-74 plus the original lines 1-3 header.

Method hashes are recorded in snapshot.json for skills/AGENTS.md, writing,
work-reduction, and lifecycle guidance. Authoring guidance hashes bind the README,
authoring guide, source-problem map, and packet identity checker. The README and
authoring guide hashes have changed since the v2 snapshot; v3 pins their current bytes.

## Static checks and next gate

The packet contains 13 inventoried files. Public and both anchor requests are byte-equal.
The exact source excerpt and both BSD license copies match the pinned checkout.
Authored Markdown lines are at most 100 characters. The answer anchors are 471 and
475 words. Arithmetic was checked from the public fixture.

No source, test, workload, candidate, or model was executed. No trial, benchmark,
freeze, registry update, skill edit, or commit was made.
Independent fidelity, solvability, leakage, rubric, and anchor review is pending.
