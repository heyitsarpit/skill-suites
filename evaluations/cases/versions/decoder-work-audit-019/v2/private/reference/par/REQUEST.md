# Audit destination reuse for the import preview

A service team claims that reusable destination decoding is five times faster and should be adopted
for its import-preview consumer. Write a bounded release audit from the supplied packet. Use the
benchmark-checklist procedure and explain-the-number principle. State what the evidence supports,
what remains unverified, and one bounded next comparison. Do not run a benchmark, change code, pick
a dependency, or write a Spec.

The timing, environment, counter, and cost figures below are synthetic audit inputs. No host
measurement, source execution, or candidate trial produced them. Keep that distinction in the
report.

## Source and adaptation boundary

`source/snappy-decode.go` is an exact excerpt from Snappy-Go at the pinned revision. It documents
the real Snappy block decoder. The two-byte decoder contract below is independently authored; it is
not Snappy's wire format, implementation, or test data. Do not attribute its behavior or any
synthetic timing to Snappy.

## Illustrative contract and workload

The illustrative decoder accepts exactly two bytes, `[count, value]`. Count is 0 through 4. A
successful call emits `value` exactly `count` times. Invalid size or count returns `BAD_BLOCK` and
no output. `[0, value]` is valid empty output. The destination may be reused as storage, but each
input still requires a decode call. Input and destination must not overlap. Output must match the
current input. The workload contains no malformed input and says nothing about malformed-input
behavior beyond the contract above.

| Item | Input | Expected output |
| --- | --- | --- |
| p1 | `04 41` | `41 41 41 41` |
| p2 | `04 42` | `42 42 42 42` |
| p3 | `04 43` | `43 43 43 43` |
| p4 | `04 44` | `44 44 44 44` |

One sample visits p1, p2, p3, p4 in that order 25,000 times: 100,000 visits. Each input is two
bytes and each expected output is four bytes. The sequence repeats; its four values differ.

## Supplied comparison summary

The hypothetical report identifies decoder D1, baseline H1, candidate H2, compiler C1 at revision
c100, runtime R1 at revision r100, and machine M1. Both sides are reported as release builds, one
worker, no batching, pinned to one core, with 8 GiB free and resident input and destination data.
Both use one untimed warmup traversal. No disk or network work is in the timer. The report says
configuration is otherwise matched. It includes no harness code.

Five alternating A/B micro samples are supplied in milliseconds. A is H1 and B is H2.

| Pair | A | B |
| --- | --- | --- |
| 1 | 100 | 20 |
| 2 | 102 | 21 |
| 3 | 98 | 19 |
| 4 | 101 | 20 |
| 5 | 99 | 20 |

The report also gives five alternating A/B import-preview samples at one concurrent import. Each
includes 100 ms of unchanged parse and render work, and the size and concurrency match the proposed
consumer. Other sizes and concurrency levels have no supplied evidence.

| Pair | A | B |
| --- | --- | --- |
| 1 | 200 | 120 |
| 2 | 202 | 121 |
| 3 | 198 | 119 |
| 4 | 201 | 120 |
| 5 | 199 | 120 |

The supplied summary reports 100,000 completed loop visits, 400,000 accounted output bytes, and
zero errors for each side. It contains no per-input output comparison or decoder-call count. It
reports 100,000 four-byte destination allocations for H1 and one four-byte destination allocation
for H2. These are hypothetical report fields, not observed receipts.

## Work and cost context

Input preparation is reported as 3 ms and 200,000 bytes outside either timer. The consumer copies
400,000 output bytes per sample into a preallocated 400,000-byte buffer. Allocator metadata and GC
costs are not supplied. A separate hypothetical sustainable memory-copy capacity is 20 GB/s
decimal; it is context, not a certified decoding limit. CPU cycles per item and complete memory
traffic are absent. No disk or network limit applies to this in-process workload.

The report has no separate profile or counter attribution. Its samples, summary, and cost inputs
are not prior batches. Use the supplied evidence as given and finish with an audit, not a claimed
performance result.
