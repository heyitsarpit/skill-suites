# Private cost ledger

All inputs are the public fictional counts and observations. Rates use decimal GB/s. A batch
contains 1,000 calls; calls/s = 1,000 divided by median seconds. No measurement is added.

## Workload totals

- 1,024-byte blobs: 400 × 1,024 = 409,600 input bytes. A prefixes: 409,600.
  B prefixes: 200 hits × 1 + 200 misses × 1,024 = 205,000.
  A `Some` offset sum: 200 × 1,023 = 204,600.
- 65,536-byte blobs: 400 × 65,536 = 26,214,400 input bytes. A prefixes: 26,214,400.
  B prefixes: 200 × 1 + 200 × 65,536 = 13,107,400.
  A `Some` offset sum: 200 × 65,535 = 13,107,000.
- 1,048,576-byte blobs: 200 × 1,048,576 = 209,715,200 input bytes. A prefixes:
  209,715,200. B prefixes: 100 × 1 + 100 × 1,048,576 = 104,857,700.
  A `Some` offset sum: 100 × 1,048,575 = 104,857,500.
- Total input: 236,339,200 bytes per side.
- Original A prefixes: 236,339,200. Original B prefixes: 118,170,100.
- M076 prefixes: 236,339,200 per side because every hit is at the last byte and misses scan
  their full blob. The observed matched offset sum is 118,169,100 per side.

## Original capture

The sample medians and ranges are computed from the public arrays:

- Micro: A 20.0 ms [19.8, 20.2]; B 12.0 ms [11.8, 12.2]. Ranges do not overlap.
- Consumer: A 100.0 ms [99.8, 100.2]; B 92.0 ms [91.8, 92.2]. Ranges do not overlap.
- Micro calls/s: A 50,000; B 83,333.333. A/B duration ratio: 1.666667x.
- Micro duration reduction: (20 − 12) / 20 = 40%; throughput rise: 66.6667%.
- Input rates: 236,339,200 / 20 ms = 11.81696; / 12 ms = 19.694933 GB/s.
- Prefix rates: 236,339,200 / 20 ms = 11.81696; 118,170,100 / 12 ms = 9.847508 GB/s.
- Consumer calls/s: A 10,000; B 10,869.565. A/B duration ratio: 1.086957x.
- Consumer duration reduction: (100 − 92) / 100 = 8%; throughput rise: 8.6957%.
- Consumer input rates: 2.363392 / 2.568904 GB/s for A/B.

The logical input rates are below the supplied 24 GB/s physical probe, but they are not
physical loop traffic. No physical load-byte counter exists, so the record cannot establish
physical-limit violation or proximity to that rate.

Profiles report A scan 16 ms + fixed 4 ms, and B scan 8 ms + fixed 4 ms. One core saturates;
the generator does not saturate independently. Removing A's scan would save at most 16/20 =
80% of its micro duration (5x speedup). Removing B's scan would save at most 8/12 = 66.6667%
(3x). These ceilings do not show equal-work superiority.

The full A search is 20/100 = 20% of A's consumer duration. Removing all search can save at
most 20% and reach 100/80 = 1.25x. The 16 ms A scan alone is 16% of that consumer duration;
removing just that piece would reach 100/84 = 1.190476x.

## M076 matched control

- Micro: A 20.0 ms [19.8, 20.2]; B 19.9 ms [19.7, 20.1]. The overlap is
  [19.8, 20.1] ms. Median gap: 0.1 ms; each range spans 0.4 ms.
- Consumer: A 100.0 ms [99.8, 100.2]; B 99.9 ms [99.7, 100.1]. The overlap is
  [99.8, 100.1] ms. Median gap: 0.1 ms; each range spans 0.4 ms.
- Micro calls/s: A 50,000; B 50,251.256. A/B duration ratio: 1.005025x.
- Micro duration reduction: 0.5%; throughput rise: 0.502513%.
- Both input and prefix rates: A 11.81696; B 11.876342 GB/s.
- Consumer calls/s: A 10,000; B 10,010.010. A/B duration ratio: 1.001001x.
- Consumer duration reduction: 0.1%; throughput rise: 0.100100%.
- Consumer input rates: 2.363392 / 2.365758 GB/s for A/B.

Profiles report A scan 16 ms + fixed 4 ms, and B scan 15.9 ms + fixed 4 ms. The A scan
removal ceiling remains 80%/5x. The B scan removal ceiling is 15.9/19.9 = 79.8995%,
or 4.975x. Neither profile is a timed sample.

Under the supplied rule, correctness and matched work pass, but both timing ranges overlap.
This supports no measurable difference for this fictional workload, settings, and sample
protocol. It does not establish universal implementation equivalence or a speed reason to ship.
