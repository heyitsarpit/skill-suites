# Static verification vectors

No vector was executed. These values are author/reviewer arithmetic checks only.

## V1. Lookup work

- S: 5,250 lookup credits.
- QuickLRU: 3,850 lookup credits.
- Difference: 1,400 lookup credits; this is operation accounting, not a measured speedup.
- If aggregating all traffic: S 5,471; QuickLRU 4,444; difference 1,027 (18.77% of S).

## V2. Source behavior at the fixture

- Initial `size` is four: three current plus three unshadowed old, capped at four.
- The `size` getter does not test expiry; F can count until removed by an expiry path.
- Enumeration order is `[A, B-new, C, D, E]`; expired F and shadowed B-old are excluded.
- Resize snapshot is `[D, E, A, B-new, C]`; it expires F, removes D, and retains
  `[E, A, B-new, C]`.

## V3. Memory proxy

- QuickLRU steady: `2 * (32 + 8 * 16) + 7 * 48 = 656 B`.
- QuickLRU resize peak: `320 + 192 + 6 * 48 + 10 * 8 = 880 B`.
- Strict-LRU high-water: `32 + 16 * 16 + 7 * 48 + 7 * 32 = 848 B`.
- QuickLRU is 10 B above the budget during resize; S is 22 B below.

## V4. Future evidence

Check promotion at a rotation boundary together with latest-value shadowing, expiry, and
enumeration. Before claiming a speedup, measure resize peak memory and representative hit mixes on
the supported runtime after semantic correctness is established.
