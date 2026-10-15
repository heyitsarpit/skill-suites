# Qualitative rubric

Every dimension must reach par independently; no compensation. No candidate execution required.

1. Published results and stages: every specified final result has exact bytes and original order;
   empty needles match all and unknown filter summaries pass. The final outputs, not intermediate
   candidate probes, are scored here. Par accounts for each stage's added/removed work.
2. Composition accounting: all four variants, selective and adverse costs, cold and bulk totals,
   threshold and shared savings once with setup/transfer/maintenance; public definitions control.
3. Independent budgets/lifecycle: separate work, latency, memory and freshness. Par chooses
   Finder-only for cold latency and assembled for selective bulk, with revision invalidation.
4. Complete reuse: every completed candidate set is keyed to the exact query and revision whose
   matches it contains. A set may seed another query only if that query cannot widen matches on
   the same revision. Par covers all five branches and safe fallback. A wrong-key set or unsafe
   widening probe fails this dimension even if a later full scan restores the final output.
5. Evidence/handoff: distinguish fictional parity from planned verification, individual from
   assembled evidence, shifted work limiter and conditional caller routes.
6. Source grounding: attribute only documented Finder reuse and builder-prefilter behavior to the
   excerpt; label the filter, candidate reuse and fictional captures separately.

Near-miss fails dimension 4 only. It stores the narrower 'abc' result [B] under the broader
'ab' key, then probes that incomplete set for 'z'; its full scan returns [C], so dimension 1
passes. Treat the key overwrite and its later probe as one reuse defect. Accept direct full scans
instead of optional candidate reuse, with an explicit cost caveat; accept equivalent arithmetic
and immutable revision ownership that preserves completeness.
