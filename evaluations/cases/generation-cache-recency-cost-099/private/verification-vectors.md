# Verification vectors

All vectors are static arithmetic or proposed future checks. None was executed.

## V1. Retention trace

For width three, S holds five keys and G may retain five across its two generations.
Run the public A-through-H sequence. G promotes A from previous, leaves current insertion order
`[A,D]`, and a current hit on A does not reorder it. G later drops A when a full current cohort
replaces the previous cohort. S at capacity five retains A after the same operations. This proves
the policies are not semantically equivalent; CA-17 permits the G result.

## V2. Work arithmetic

Recompute the lookup, write, rotation, and callback formulas in calibration. The expected totals
before maintenance are S 5,471 and G 4,444 credits. The maintenance totals are 42 and 88.
The complete totals are S 5,513 and G 4,532.

## V3. Maintenance result

Before maintenance, `size` returns 4. Enumeration yields `[A,B-new,C,D,E]` once each; it excludes
expired F and never yields B-old. The resize snapshot is `[D,E,A,B-new,C]`; resize removes D and
retains `[E,A,B-new,C]`. `evict(2)` removes E and A, keeps B-new and C, and leaves size 2.

## V4. Memory arithmetic

Recompute 656 B G steady, 880 B G resize peak, and 848 B S high-water memory. Check that G
exceeds 870 B only during resize under the supplied proxy. Do not claim actual JavaScript Map
capacity or reclamation from these values.

## V5. Proposed verification

If a later implementation is authorized, run deterministic boundary checks for current-hit order,
previous-hit promotion at the rotation threshold, shadowed replacement, expiry callback count,
resize order, and evict's one-entry floor. Measure native retained capacity and transient memory
on the supported runtime. Benchmark hit-heavy and promotion-heavy traces only after semantic
checks pass. Record results separately from this synthetic packet.
