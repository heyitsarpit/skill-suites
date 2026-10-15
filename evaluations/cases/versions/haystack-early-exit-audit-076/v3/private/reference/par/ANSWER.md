Do not adopt B for speed on these captures. The original comparison uses different first-hit
positions. M076 matches input bytes, but its micro and consumer ranges overlap under the stated
rule, so it supports no measurable difference for this fictional workload and protocol.

The source excerpt documents a first-byte search that returns an index or `None`, with any
index inside the slice. Invalid-UTF-8 byte handling is an explicit C076 adaptation. The
implementations, harnesses, profiles, data, measurements, and commands are fictional records;
no run or profile was performed.

## Original capture

The arrays give micro medians/ranges of A 20.0 ms [19.8, 20.2] and B 12.0 ms [11.8, 12.2].
For 1,000 calls, that is 50,000 versus 83,333.333 calls/s, a 1.666667x duration ratio,
40% lower duration, and 66.6667% higher throughput. Consumer medians/ranges are A 100.0 ms
[99.8, 100.2] and B 92.0 ms [91.8, 92.2]: 10,000 versus 10,869.565 calls/s, 1.086957x,
8% lower duration, and 8.6957% higher throughput.

The raw counts total 236,339,200 input bytes. A's required prefixes total that amount. B's
total is 118,170,100: half the bytes for misses plus one byte for each of 500 early hits.
Micro input rates are 11.81696/19.694933 GB/s for A/B; prefix rates are
11.81696/9.847508 GB/s. These are logical counts, not physical loop traffic. The 24 GB/s
probe does not bound measured physical traffic because no loop load-byte counter exists.

Both sides complete and consume 1,000 calls, each with 500 correct `Some`, 500 correct `None`,
and zero reported failures. A's `Some` offset sum is 118,169,100; B's is zero. They are correct
on their own manifests, but WA076 puts hits at the last byte and WB076 puts them at offset
zero. Equal sizes and hit counts therefore do not establish equal first-match work. The
original rule also requires equivalent work, which this capture does not satisfy. Neither loop
is shown incorrect.

Profiles put 16 ms of A's 20 ms and 8 ms of B's 12 ms in the scan, with 4 ms fixed work.
One core is saturated and the generator does not saturate separately. Removing A's entire scan
would save at most 80% of micro duration, or reach 5x speedup. Removing B's scan would save at
most 66.6667%, or reach 3x. The 16 ms A scan is 16% of the 100 ms consumer duration; removing
only it would reach at most 1.190476x. Removing the full 20 ms search saves at most 20%, or
reaches 1.25x.

## M076 matched control

M076 verifies byte-for-byte WA076 equality. Both sides have 1,000 consumed calls, the same
500/500 result counts, zero reported failures, the same 118,169,100 sum of `Some` offsets, and
236,339,200 input and required-prefix bytes. Late hits and misses require full prefixes on
both sides. The original production sizes and hit placement are represented.

Micro medians/ranges are A 20.0 ms [19.8, 20.2] and B 19.9 ms [19.7, 20.1]. Rates are
50,000/50,251.256 calls/s; the duration ratio is 1.005025x, with 0.5% lower duration and
0.502513% higher throughput. Both ranges overlap. Consumer medians/ranges are A 100.0 ms
[99.8, 100.2] and B 99.9 ms [99.7, 100.1]. Rates are 10,000/10,010.010 calls/s; the ratio
is 1.001001x, with 0.1% lower duration and 0.100100% higher throughput. Those ranges also
overlap. Both sides have 236,339,200 input and required-prefix bytes; micro input and prefix
rates are 11.81696/11.876342 GB/s.

The predeclared rule requires correctness and equivalent work as well as non-overlapping
ranges. M076 passes the first two checks and fails the last. It supports no measurable
difference under these fictional conditions, not universal implementation equivalence.

The awaited downstream work is 80 ms per batch. Search is 20/100 = 20% of A's consumer path;
the consumer median gap is within the observed ranges. The consumer result supplies no speed
reason to ship B. All records remain fictional, and none establishes runtime behavior.
