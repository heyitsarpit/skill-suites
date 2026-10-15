# Independent review: inflight-equivalence-filter-work-096 v5

- Reviewer: `/root/lane_performance/review_096v5`
- Verdict: **PASS; trial-ready** for a bounded candidate trial under the current protocol
- Reviewed: `2026-10-15T09:31:04Z`
- Case aggregate SHA-256:
  `3386e6f5fb10f01c1b922b83b2ff33b7b84cb0475ca7f283e41fea05f3b1d0b3`
- Snapshot JSON SHA-256:
  `061e6d78d1413651af03fde50bda4c0357f8eb6f31e78d5d5856a9b91a463cce`

## Packet and history

The current protocol and authoring instructions support a static independent review before any
freeze or trial. The read-only packet guard passes for v1 through v5. V5 has 15 catalogued files;
its byte sizes, file hashes, exact inventory, aggregate, and both reference request copies match
the external snapshot. Public and private paths are disjoint.

All preserved case packets are unchanged from their saved inventories and aggregates:

- V1: `169bbf2d71023e243d3c8cce64faaef2a1e5d32f6562856e460c3cf0d3ad7ae1`
- V2: `cad7dc8a0e503edd09229e8b6f38ee0504cd0bd3c8afef9542fdd44bed8246ff`
- V3: `99d726d53f84ec5b81af37a261459303494af63d982554504d1ffaa4a4527db3`
- V4: `0f968533d201173d6ef2187b45acd9f703baed4f30d55fbecf5652fd2e4ec9db`

Their saved snapshot digests also match: V1 `d6c9e903…16eaf0a`, V2
`f30669cc…dcaa6df`, V3 `cffc20ee…c88459`, and V4
`a4bfe5ba…e813571`. No prior case or snapshot bytes need repair.

## Source, license, and method pins

Both source checkouts are at their full pinned commits and their working trees are clean. The
groupcache excerpt exactly matches `singleflight/singleflight.go:23-63` at
`2c02b8208cf8c02a3e358cb1d9b60950647543fc` (file SHA-256
`52545d8d1acb1288a8225eecc630156ae0e150d79b92178a45c44b11f977e803`). Its included Apache-2.0
license matches upstream byte-for-byte. The memchr excerpt exactly matches
`src/memmem/searcher.rs:965-992` at `bd6068c30e9074a90c285e47912fa0b047d07597` (file
SHA-256 `da0581eabbd3a27127e578f4e178e519399b1dddba7856f5b1968d69f096efd5`). The selected MIT
license, from the upstream MIT OR Unlicense choice, matches upstream byte-for-byte. Copyright,
license, range, commit, and adaptation statements agree across the prompt, case metadata, and
provenance. All six method pins match current files.

One nonblocking archive issue remains: `private/source-excerpts.md:13,64` uses `[g]` and `[m]`
reference links without definitions in that file. The public request defines working links to both
pinned repository trees, and the exact source paths, lines, commits, and hashes remain recorded in
the case metadata, provenance, and snapshot. This does not prevent source verification or a trial,
but the private excerpt links themselves do not render.

## Arithmetic, rubric, and anchors

I recalculated all four totals from the public counts and charges:

- Reference: `20*100 + 20*10*10 + 20 = 4020`.
- Outstanding-result reuse only: `10*100 + 20*10*10 + 20 + 30 + 20*2 = 3090`.
- Optional signal only: `20*100 + 20*10 + 80*10 + 20 = 3020`.
- Both: `10*100 + 20*10 + 80*10 + 20 + 30 + 20*2 = 2090`.

The signal rejects six entries and leaves four for validation, so the 20 callers test 200 entries
and validate 80. Reuse saves 1,000 load units and adds 30 startup plus 40 bookkeeping units;
filtering saves 1,200 validation units and adds 200 test units. Combined net savings are 1,930.
The combined shape is 10 below the 2,100 work cap. One active pair retains 320 bytes, below 400.
The latency captures are explicitly unmapped to designs, so latency remains unknown. Work, memory,
freshness, and latency are kept separate.

The rubric is entailed by the public assignment, contract, workload, and bounded handoff. It scores
all five dimensions without requiring the par anchor's headings, method, or order. Calibration
allows contract-valid alternatives with explicit, auditable charges; it does not treat the four
known ledger rows as an exhaustive answer key. The par anchor is contract-valid and covers its
selected design. The anchor requests are byte-identical to the public request. The answer diff
contains one consequential change: the near miss allows a changed policy to reuse an outstanding
result, contrary to the five-field equivalence rule. Its other dimensions remain at par.

## Prompt leakage and trial boundary

The candidate prompt names the upstream projects as provenance and describes the workload's raw
capabilities and behavioral constraints. It does not name the two optimization strategies or
their combinations, provide a precomputed total, or prescribe an ordered method sequence. The
prompt's tuple-order and exact-result language specifies required behavior, not a work-reduction
recipe. It asks for a bounded finding in the candidate's chosen structure.

The packet is ready for a trial after the protocol's preparation and freeze steps. This review was
static: no candidate, product code, test, benchmark, or trial was run; no case bytes, freeze,
registry, skill, or commit were changed. Only this v5 independent-review pair was written.
