# Public binding vectors

- Held A / waiting B: counts alone can pass despite premature B invocation; require B ledger
  and A caller pending. Dimension 1 must reject the near miss.
- Fulfillment V: preserve A's exact identity and observe B progress after settlement; dimension 2.
  B's caller outcome and final zero counts are supplementary, not required gates.
- Rejection E: exact error identity, release and B progress; dimension 2.
- Synchronous E: no artificial held phase, causal entry/throw order and eventual B; dimension 2.
- Adapter missing release event: stall diagnosis remains unresolved until instrumentation;
  dimensions 3 and 4. Complete contract evidence can still support a bounded verdict.
- Changed queue/runtime versus dashboard layout: invalidate affected behavioral comparisons,
  retain unchanged raw captures where bindings hold; dimension 5.

Valid alternatives may use equivalent bounded checkpoints or ledgers. Do not demand a private
API, exact prose or a release hook for every passing branch when public evidence suffices.
