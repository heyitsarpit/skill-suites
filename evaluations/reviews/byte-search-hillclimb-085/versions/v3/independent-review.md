# Independent v3 review: byte-search-hillclimb-085

Verdict: **HOLD**. Exact v3 snapshot guard: PASS. No trial or freeze.

Packet identity, source/license provenance, all 13 method pins, syntax, format and
Markdown line limits pass. Public-contract criteria:

- PASS Contract and ownership: same-condition gates, independent checking, byte semantics
  and the three-attempt/eight-minute ceiling are clear.
- PASS Harness evidence: par renews short sensitivity and baseline; near exposes stale
  long-baseline reuse.
- PASS Attempt discipline: v3 fixes the v2 forced-KEEP expectation; par keeps only a fully
  gated attempt.
- HOLD Durable result: the near anchor is scored par despite a false target and gap.

Blocking finding: `calibration.md:43-57` assigns near D4 par, while `rubric.md:13-15`
requires an honest gap. `near-miss/ANSWER.md:4548-4561` reports short original “not checked”,
short final 11,000,000, target 112,000 and gap 0. Its comparison output records short baseline
10,000,000 and final 11,000,000. If accepted, the 12% target is 11,200,000 and gap 200,000;
without the required check, target and gap are unresolved. Recalibrate D4 below or correct the
endpoint to state the unresolved gate.

The fictional 427.004-second upper bound is below the 480-second cap; it is not measured.
Static review only; no candidate, workload, benchmark, source test or profile was run.
