# Static judgment vectors and valid alternatives

- At time 1049 a value with deadline 1050 is returned by get; at 1050 it is absent.
- With no injected clock, expiry follows Date.now: has is true before and false at the deadline.
- A separate cache instance reports has true at 2049 and false at deadline 2050.
- Replacing at 3040 starts a new TTL: get keeps the replacement value at the old deadline and
  immediately before the renewed deadline, then misses at that deadline.
- T1 is the first complete get path and owns the clock seam. T2/T3 each require T1, not each other.
- T0 stays done; T99 remains unrelated. In-scope initial frontier contains T1 only.
- Missing product checkout prevents product checks; workflow CLI observations do not substitute.

Different Task IDs for the new work are valid if the supplied T1 is reused, has and refresh stay in
separate Tasks, and all Plan outcomes remain covered. No clock-only Task may precede the first
observable get boundary path.
