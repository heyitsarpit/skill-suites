# Static verification vectors and arithmetic

The fixed checker covers empty input, first/middle/last matches, absence, and immutability. It
also checks all 256 needles against a 512-byte vector with a repeated byte range, verifying the
first match for every byte value. The timed worker checks 10000 completed searches, the expected
digest, final input bytes, and zero errors. No module was run.

Short: size 32, searches 10000, bytes 320000, digest 310000. Long: size 4096, searches 10000,
bytes 40960000, digest 40950000. The short submethod does not establish the long gate.

Sensitivity passes only when the delayed median rate is at least 10% lower than baseline and
its range is disjoint from the baseline range. A candidate short gate passes only with at least
12% median gain, candidate minimum above baseline maximum, zero errors, matching condition and
source identities, and all required controls/checks.

The fictional par vectors in `calibration.md` yield sensitivity decrease 13%, candidate gain 12%,
and disjoint ranges. The fictional near-miss's correct short arithmetic is +10%, with a projected
target of 11200000 and raw gap 200000 only if the short baseline is valid. No synthetic number is
observed evidence.
