# Static public entailment vectors

V1 public requirement/observation 1 → gate 1: reserve A/B before callbacks;
held A keeps C waiting.
V2 observation 2 → gates 1/3: fulfillment, rejection and synchronous throw release exactly once;
original cause and returned value remain public. Adoption alone is not completion evidence.
V3 observation 3 → gates 1/5: G has no invocation, FIFO unchanged, bounds are two active/four
waiting.
V4 observation 4 → gates 1/5: reentrant H cannot bypass older waiters or add a slot;
self-await can hang.
V5 requested output → gates 2/3/4: ownership handoff, protocols, contracts,
closure and both callers are concrete. Caller sink failure retains both causes rather than inventing
queue retry policy.

These are static reasoning vectors, not executed tests. No private criterion adds a public feature.
