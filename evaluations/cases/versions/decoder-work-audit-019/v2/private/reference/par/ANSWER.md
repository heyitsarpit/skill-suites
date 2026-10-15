# Release audit

The synthetic samples show a fivefold microbenchmark duration difference, but they do not support
a real fivefold decoder speedup or an adoption decision. Equivalent successful work is not
established.
The packet is hypothetical, and it omits the harness, actual decode-call counts, and per-input
output checks.

The source excerpt is from Snappy-Go's pinned `Decode` function. Its API permits reusing a large
destination slice, then invokes `decode` with the current source bytes. That supports the narrow
source fact that destination reuse can avoid a new output allocation while still decoding the
current input. The excerpt implements Snappy's block format. It does not implement or validate the
request's independent two-byte count/value format, and it says nothing about speed.

The supplied micro medians are 100 ms for H1 and 20 ms for H2, with ranges 98-102 ms and 19-21 ms.
The consumer medians are 200 ms and 120 ms, with ranges 198-202 ms and 119-121 ms. Those are
hypothetical values, not observed results. The settings are reported as matched, but no harness is
available to check the candidate path or the stated timing boundary. No profile or counter
attribution identifies a limiter, so a source-based guess would not fill that gap.

Equal loop visits, accounted byte totals, and zero errors do not show that each distinct input was
decoded or that the corresponding output was correct. The report lacks calls per input and
value-by-value output validation against p1 through p4. The allocation totals report a separate
hypothetical reduction from 100,000 four-byte allocations to one. They do not establish equivalent
decode work or measured benefit.

At the stated import size and single concurrency, the hypothetical consumer median falls from 200
to 120 ms, a 40% duration reduction. That comparison includes 100 ms of unchanged parse/render
work. It cannot support a deployment result because both the times and reported counters are
synthetic, and the candidate work is unverified. The 400,000-byte copy and supplied 20 GB/s capacity
are context only; they do not identify a decoding bound. Preparation is outside the timer, and
allocator metadata, GC cost, CPU cycles, and complete memory traffic are absent.

One bounded next comparison would run the same four-item, 100,000-visit sequence through fresh and
reused destinations under the stated consumer boundary. Retain the sample schedule and environment,
count actual decoder calls, compare every output with its current input, and record errors. Profile
separately and report the consumer result for the stated size and concurrency. Those results would
be new measurements; the packet contains none.
