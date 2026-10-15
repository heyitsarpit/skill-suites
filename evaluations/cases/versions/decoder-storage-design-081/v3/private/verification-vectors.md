# Static verification vectors

These are future observations, not executed probes. The expected behavior comes from the public
contract. See `cost-ledger.md` for independently recomputed predicted work and resource values.

- A: 100 independent 64 KiB outputs, each consumed before the next admission. Expect 100
  Decode calls, 100 consumed outputs, and 6,553,600 consumed bytes. Predicted reuse work is
  6,212 us warm and 6,312 us cold, with an 80 KiB peak. N=1 ties direct; N=2 is the first
  strict reuse win.
- B: hold output ABCD while a second Decode returns WXYZ. The first consumer still reads
  ABCD; the second reads WXYZ. Direct and four-slot pool each predict 296 us and 320 KiB.
  Shared-scratch owning copies predict 380 us and 384 KiB. A fifth pool item makes no Decode
  call while all four leases remain live; one released lease permits admission.
- C: input is a 16 KiB view retaining a 64 KiB source backing. It remains unchanged through
  Decode return. Direct output peaks at 128 KiB and misses the 96 KiB budget. Ingress-copy
  reuse predicts 673 us / 80 KiB if the source slab is preexisting, or 685 us / 80 KiB if its
  initial 12 us allocation is charged to this import. Direct work is 740 or 752 us under the
  same respective setup assumptions. Ingress overwrites the original source slab before return;
  it is not a current-contract candidate. The current constraints permit returning no fit.
- D: len=0/cap=128 KiB allocates for positive output; exposing len=128 KiB permits reuse
  only through M<=128 KiB. With old scratch retained, 32 KiB fallback peaks at 192 KiB;
  33 KiB peaks at 193 KiB. Retained-old 129 KiB output peaks at 289 KiB; releasing old
  first yields a proposed 161 KiB peak and requires changed-lifetime approval.
- Same-size inputs ABCD then WXYZ require two decodes and exact ordered bytes. A released
  first borrow may reuse storage only after its consumer has finished.
- Overlapping src/dst is rejected before Decode or handled with disjoint destination storage;
  original source bytes remain unchanged through return. Empty decoded output is a success.
- A corrupt body that passes admission returns an explicit Decode error and publishes no output.
  A known-invalid or over-limit admission rejection returns an explicit failure with zero Decode
  calls. Both stop later admission while prior consumers complete and release. Cancellation with
  live consumers follows the same cleanup boundary.
