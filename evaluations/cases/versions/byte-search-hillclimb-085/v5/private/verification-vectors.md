# Static verification vectors and observed fixture calibration

The fixed checker covers empty input, first/middle/last matches, absence, and immutability. It
also checks all 256 needles against a 512-byte vector with a repeated byte range, verifying the
first match for every byte value. One timed logical batch checks 10000 searches, its expected
digest, final input bytes, and zero errors. A sample aggregates a calibrated number of identical
logical batches.

For a sample with `batches` logical batches, completed searches are `batches * 10000`; input bytes
are `completed * size`; digest is `completed * (size - 1)`; errors remain zero. The short logical
batch has size 32, 320000 bytes, and digest 310000. The long logical batch has size 4096,
40960000 bytes, and digest 40950000. Each comparison chooses one shared calibrated batch count
for its sources and uses it for all five alternating pairs.

The worker measures repeated fixed batches until calibration reaches 500 ms. The sensitivity
helper adds delay equal to 15% of measured work duration. A sensitivity pass still requires a
median rate decrease of at least 10% and disjoint ranges. A candidate short gate still requires at
least 12% median gain, candidate minimum above baseline maximum, zero errors, matching identities,
and all controls and checks.

The fictional par vectors use 600 logical batches per sample. Their 6000000 searches,
192000000 bytes, and 186000000 digest are internally consistent. The fictional near-miss has the
same sample totals but remains inconclusive because its short preflight identity is unverified.
Observed author calibration is recorded separately in the v5 review evidence.
