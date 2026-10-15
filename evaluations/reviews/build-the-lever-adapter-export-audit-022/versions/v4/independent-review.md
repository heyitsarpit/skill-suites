# Independent review: build-the-lever-adapter-export-audit-022 v4

Verdict: PASS

## Packet identity and guards

- Case SHA-256: 91d2a905e2525e6e6ebbe4f91cd3869ba50444e44af674be9411440cb819da2f
- Snapshot JSON SHA-256: da51a32f09c0b28059e7352810fb5ef0763c891f5afd74bfe83daa974b7bc390
- The snapshot digest matches the authoring handoff. The read-only check-packet guard passed:
  listed and actual paths match, public/private paths are disjoint, byte lengths and file hashes
  match, the aggregate case hash matches, and the private request copies match the public request.
- The packet uses file and aggregate hashes; it declares no line-number anchors. All local
  source-binding hashes matched. The pinned Hono maintaining guide and MIT license also matched
  their recorded hashes. No v4 candidate, fixture, or CLI execution was performed.

## Review

The public request and fixture README define one small audit over three synthetic adapter records.
They require a hand-derived Alpha row, an independent full report, clean and simultaneous
kind-plus-target checks, input preservation, two local Node commands, and observed receipts.
The rubric maps those duties across its four dimensions. The par answer and verifier exercise the
same public rules; the verifier compares both the hand row and full report and checks clean data,
combined defects, and input preservation. Evidence: public request lines 15-34; fixture README
lines 8-24; rubric lines 5-22; par verifier lines 6-20.

The near miss contains one consequential defect: its else-if suppresses target reporting when kind
is already wrong. It therefore omits Gamma's target issue, which the full public oracle requires.
This is the named single-branch failure in calibration, and it is caught by full-report comparison.
The public fixture contains input metadata and issue rules, not a complete audit implementation.
Evidence: calibration lines 9-16; near-miss audit lines 7-14; fixture README lines 14-19.

The method pins match the captured build-the-lever and design-for-verification methods. Both call
for a hand-derived first unit, a small rerunnable tool, and independent evidence, which the request
and par implement. The Hono source lock records commit
588ec13fa68ea44fed1b5e1b503341db2bf09d70; the pinned maintaining guide supports independent adapter
versions and a separate manual first-publish action. The synthetic fixture does not claim that its
metadata schema or audit algorithm is upstream behavior. The local Hono source directory lacks Git
metadata, so this review verified the pinned guide and license bytes rather than asserting the
entire source tree's Git revision. Evidence: case.json source bindings; private provenance; Hono
maintaining guide lines 31-34 and 58-72.

The coding scope is plausibly achievable in eight minutes: the fixture is three records, the audit
is one pass over supplied metadata, and the selected verifier uses small in-memory variants. Node
22+ is the only runtime requirement and no install or network is needed. This is a static
feasibility judgment; eight-minute completion remains unmeasured, as calibration states.

The packet identity guard confirms the public/private boundary and exact contents. No public
solution leak was found. Blockers: none.
