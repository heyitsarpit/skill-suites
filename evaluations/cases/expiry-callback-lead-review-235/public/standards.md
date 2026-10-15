# Binding project standards

S1: production code uses explicit imports and exported public
factories; no ambient global clock. S2: production expiry comparisons use the injected clock and
expire at the inclusive deadline. S3: record consumer consequences through public read/exists,
held and releases boundaries.

S3 governs review evidence, not an internal implementation shape. No rule forbids an inline
comparison or requires using a particular helper. Performance preference alone is not a
violation. A hypothetical failing test is not observed evidence. Supplied receipts retain their
conditions.
