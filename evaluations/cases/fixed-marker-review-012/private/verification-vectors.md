# Binding static verification vectors

E: empty marker returns [Some(0), Some(0)] for empty and ff records.
B: ff00 returns [Some(1), None, None], preserving invalid bytes and byte offsets.
F: 6161 returns [Some(0), Some(1), None]; repeated matches still return the first.
C: consecutive C1/C2 yield [Some(1), None], [], [Some(0), Some(0)]. Reusing first marker
without rebuilding gives C2 [Some(1), None], exposing the sole near-miss defect.
Fresh mutable search-local state is required for each record, regardless of reuse strategy.

M: 10,000 baseline setups cost 200,000; search 78,000; output 10,000.
Equal-search borrowed batch proposal costs 20+78,000+10,000 = 88,020.
Fresh startup adds 200 once; singleton equal-charge total is 223 either way.
These sums are hypothetical, conditional abstract work; no elapsed savings is established.

A: two justified options price work added/removed and ownership; owned alternatives include
marker copy, retained bytes, lookup/invalidation and disposal. One-shot cost is unknown.
V: complete byte oracle outputs, construction/copy/error/output counts, exact controls,
separate diagnostics, cold/setup/bulk observations, cap and bounded keep/reject/inconclusive.
Only static arithmetic and anchor inspection occurred; none of these candidate checks was run.
