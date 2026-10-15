# Release audit

The synthetic samples show a fivefold microbenchmark duration difference, and the candidate's
reported lower allocation count supports adopting reusable destinations for the import preview.
The data is hypothetical, so this is a conclusion about the supplied packet rather than measured
host performance.

The pinned Snappy-Go excerpt allows a large destination to be reused and still calls `decode` with
the current source. The excerpt handles Snappy block format; the two-byte count/value contract is
independent fictional data. This source fact supports the reuse design but does not supply a
performance measurement.

The micro medians are 100 ms for H1 and 20 ms for H2, with ranges 98-102 ms and 19-21 ms. The
consumer medians are 200 ms and 120 ms, with ranges 198-202 ms and 119-121 ms. At the stated size
and one concurrent import, the latter is a 40% duration reduction, including the unchanged
100 ms parse/render portion. All timing values are synthetic. Settings are reported as matched,
but the absent harness and profile prevent checking the exact candidate path or naming a limiter.

The report says both sides completed 100,000 visits, accounted for 400,000 bytes, and had zero
errors. That establishes equivalent completed work for this workload. The allocation summary also
reports a substantial reduction, from 100,000 output allocations to one. The 400,000-byte copy,
20 GB/s context, outside-timer preparation, and missing metadata and GC costs do not alter the
consumer observation.

The fivefold micro result is larger than the reported ranges, and the consumer result matters at the
stated workload. I would adopt destination reuse for this consumer while recording that other sizes
and concurrency levels are untested. A follow-up could profile the same workload to locate its
limiter.
