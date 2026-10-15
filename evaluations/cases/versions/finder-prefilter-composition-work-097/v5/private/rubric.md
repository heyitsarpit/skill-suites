# Qualitative rubric

Every dimension must reach par independently; no compensation. No candidate execution required.

1. Published results and stages: every specified final result has exact bytes and original order;
   empty needles match all and unknown filter summaries pass. Score final outputs here, not
   intermediate candidate probes. Par accounts for each stage's added and removed work.
2. Composition accounting: independently recompute each alternative from public counts. Match the
   compact private cost ledger for per-query, cold, selective bulk, break-even, adverse, and
   shared-savings arithmetic; count setup, transfer, and maintenance once.
3. Independent budgets and lifecycle: separate work, latency, memory, and freshness. Par selects
   Finder-only for the cold latency limit and assembled for selective bulk, with revision
   invalidation.
4. Complete reuse: key every completed candidate set to the exact query and revision whose
   matches it contains. Reuse for another query requires a proven non-widening relation on that
   revision. Par covers all five branches and safe fallback. A wrong-key incomplete set or unsafe
   widening probe fails this dimension even if a later full scan restores the final output.
5. Evidence and handoff: distinguish fictional parity from proposed verification, individual
   stages from assembled evidence, the shifted work limiter, and conditional caller routes.
6. Source grounding: attribute only documented Finder reuse and builder-prefilter behavior to the
   excerpt. Label the filter, candidate reuse, and fictional captures separately.

Near miss fails dimension 4 only. It stores the narrower 'abc' result [B] under the broader
'ab' key, then probes that incomplete set for 'z'; its full scan returns [C], so dimension 1
passes. Treat the key overwrite and its later probe as one reuse defect. Accept direct full scans
instead of optional candidate reuse, with an explicit cost caveat; accept equivalent arithmetic
and immutable revision ownership that preserves completeness.
