# Static discriminating vectors

These are required future observations,  not executed probes. Both complete anchors include these
expectations;  the near-miss shared-view rule contradicts the retained-output vector. All values
derive publicly.

- A100 independent64 KiB results,  disjoint input,  release each before next:100 decodes, 100
  consumes, 6, 553, 600 bytes,  one64 KiB scratch, 80 KiB backing,  warm6, 212/cold6, 312 us
  predicted. N1 ties74 us;  N2 costs136 reuse vs148 direct.
- B holdABCD while second Decode returnsWXYZ: first remainsABCD. Four outputs survive until wave
  complete;  direct/leased backing320 KiB/work296 us. Shared scratch plus own copies384
  KiB/work380 us. Borrowed shared view cannot satisfy the hold;  serial wait cannot progress
  before all four decode.
- C original16 KiB source slice retains64 KiB backing;  immutable through return. Disjoint fresh
  output peak128 KiB/work740 us fails96 KiB. Proposed ingress-copy destination overwrite peak80
  KiB/work673 us violates original-source contract;  no adoption before reconciliation. Never
  treat16 KiB view as16 KiB retained backing.
- D len0/cap128 with positive output allocates;  reslice128 permits reuse for M<=128. Existing
  scratch+input160 KiB;  fallback32 gives192 KiB and33 gives193. Retained-old growth129 gives289
  KiB;  old-release-first161 is a proposed changed lifetime,  not assumed. Missing size
  maximum/costs/release evidence keeps decision unresolved.
- ABCD/WXYZ exact bytes/order/calls;  empty success;  overlapping ranges reject or disjoint
  fallback with sources unchanged;  corruption/too-large no publication and stop admission;
  cancel live consumers waits release;  fifth pool admission waits until one of four leases
  releases. Assertions concern caller-visible behavior,  not source execution receipts.
