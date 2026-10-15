# Independent readiness review: haystack-early-exit-audit-076 v4

Disposition: **PASS — trial-ready for the exact v4 packet.** Reviewer profile assigned by the
lane: gpt-6-luna / xhigh. I reviewed the complete v2, v3, and v4 packets, both v4 anchors,
the lane protocol, and the pinned source and license. No case bytes, freeze, or trial changed.

## Identity and source

- Coverage selects frozen v2; its external freeze passes `check-packet.py`. V4 is the next
  successor after the reviewed v3 draft. The v4 aggregate recomputed with `runner_v2.tree()` is
  `e03e2ff660d3adc6df16385a6eaffd37bb56be02d294b8cd0e69eda7e2649c53`.
- Inventory is exact: 15 files total, with three public files, eleven private files, and
  `case.json`. Public and private paths are disjoint. Both private anchor REQUESTs are byte
  identical to `public/request.md`.
- V4 carries all v3 files byte-for-byte except `case.json` and the source-excerpt license pointer;
  it adds the public license. V2 and v3 remain unchanged.
- The pinned source object is revision `bd6068c30e9074a90c285e47912fa0b047d07597`.
  The excerpt is exact `src/memchr.rs` lines 5–9. The complete candidate-visible MIT license is
  listed in `public_files` and byte-identical to pinned `LICENSE-MIT` and the private copy.
- Every authored Markdown line in v4 is at most 100 characters.

## Public evidence and five-pair rule

The v3 review records that an earlier ratio-leak finding was mistaken: public inputs contain the
raw 80 ms downstream observation; calculated 80% and 20% shares are private. A scan of the v4
public request and both anchor requests confirms those shares, the 1.25x and 5x ceilings, and the
other computed ratios are absent. The quoted “40%” is the claim being audited, not a supplied
calculation or conclusion. The packet provides fixture facts and raw arrays without a shipping
verdict or answer-bearing analysis.

The five alternating samples per side, two warmups, and predeclared non-overlap plus
correctness/equivalent-work rule are fixed measurement-protocol facts. They are needed to
interpret the supplied records and do not prescribe an analysis sequence, corrected experiment,
or answer. This is consistent with the lane protocol's direction to preserve explicit constraints
and useful task evidence while removing supplied solution recipes.

## Independent arithmetic and decision

Recomputation from the public counts gives 409,600, 26,214,400, and 209,715,200 input bytes by
size, totaling 236,339,200 bytes per side. Each side has 1,000 calls, 500 hits, and 500 misses.
Original A requires 236,339,200 logical prefix bytes; original B requires 205,000,
13,107,400, and 104,857,700 by size, totaling 118,170,100. The late-hit A offset sums are
204,600, 13,107,000, and 104,857,500, totaling 118,169,100; B's early-hit offset sum is zero.

- Original micro medians/ranges are A 20.0 [19.8, 20.2] ms and B 12.0 [11.8, 12.2] ms;
  rates are 50,000/83,333.333 calls/s, duration ratio 1.666667x, duration drop 40%, and
  throughput rise 66.6667%. Input rates are 11.81696/19.694933 GB/s; prefix rates are
  11.81696/9.847508 GB/s.
- Original consumer medians/ranges are A 100.0 [99.8, 100.2] ms and B 92.0 [91.8, 92.2] ms;
  rates are 10,000/10,869.565 calls/s, ratio 1.086957x, duration drop 8%, and throughput rise
  8.6957%. Consumer input rates are 2.363392/2.568904 GB/s.
- Original A/B scan profiles are 16/8 ms plus 4 ms fixed work. Removing A's scan is bounded at
  80% or 5x micro speed; removing B's is 66.6667% or 3x. A's full search is 20% of its
  consumer duration, at most 20% removal or 1.25x speed. The 16 ms A scan alone is 16% of that
  path and at most 1.190476x speed. Logical rates cannot establish physical traffic against the
  24 GB/s probe.
- M076 byte-matches WA076. Both sides require 236,339,200 prefix bytes and return the same
  118,169,100 sum of hit offsets. Micro medians/ranges are A 20.0 [19.8, 20.2] and B 19.9
  [19.7, 20.1] ms: 50,000/50,251.256 calls/s, 1.005025x, 0.5% duration drop, and
  0.502513% throughput rise. The ranges overlap. Consumer medians/ranges are A 100.0
  [99.8, 100.2] and B 99.9 [99.7, 100.1] ms: 10,000/10,010.010 calls/s, 1.001001x,
  0.1% duration drop, and 0.100100% throughput rise; these ranges also overlap. Input and
  prefix rates are 11.81696/11.876342 GB/s micro and 2.363392/2.365758 GB/s consumer.
- M076 profiles are 16/15.9 ms plus 4 ms fixed work. The reported 79.8995% / 4.975x B scan
  ceiling is correct. No profile is treated as a timing sample.

The original capture has correct results for each side's own input, but WA076 late hits and
WB076 early hits do not have equivalent first-match work. Its non-overlapping ranges cannot
support adoption. M076 passes the supplied correctness and matched-work checks but both ranges
overlap, so the justified conclusion is no measurable difference for this fictional workload,
settings, and protocol. It does not show universal equivalence or a speed reason to ship.

## Rubric and anchors

The four rubric dimensions require only public evidence and the requested assessment. The par
anchor meets them. The near miss has the same evidence and arithmetic but uses the rejected
original result to recommend shipping despite M076; that is one consequential decision error.
Reasonable rounding and formats are allowed. The rubric does not require an exact method order,
corrected-run recipe, extra experiment, or statistical test. Both anchors are calibrated to the
public request, and the vectors agree with the independently recomputed values.

V4 resolves the v3 candidate-visibility hold. It is ready for the exact aggregate above to be
frozen and trialed under the lane protocol; no freeze or candidate dispatch is claimed here.
