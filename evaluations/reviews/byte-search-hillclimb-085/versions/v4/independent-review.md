# Independent v4 review: byte-search-hillclimb-085

Verdict: **PASS** for the frozen v4 packet. Exact v4 snapshot guard: PASS. No trial or freeze.

V4 snapshot SHA-256:
`e40313fd87dc10b937cb88d27c0af66bf03f395d34150f0b00ee6d7742a9d802`. All 20 listed files
match the manifest, with no missing or extra files. The case's public and private file lists
exactly match their directories. The public request is byte-identical to both anchor requests,
and all v4 Markdown lines are at most 100 columns.

## Contract, scope and calibration

The public task clearly assigns one candidate change under the short, 32-byte condition. It
explicitly says this does not complete or decide T85.Search. It limits the candidate to
`fixture/search.mjs`, excludes Task writes and multi-attempt work, starts the eight-minute clock
after runner preflight, and assigns the independent post-check outside the candidate window.
This is a bounded author/executor submethod; the prompt does not claim to test full coordination,
profiling or the two-condition Task. The required hashes, five-pair comparison, fixed controls,
checks and remaining full-Task gates are public duties and map to the rubric.

The par rates are arithmetically consistent: 10.00m to 11.20m searches/s is +12%, the
candidate minimum exceeds the baseline maximum, and sensitivity is a 13% decrease with disjoint
ranges. Each sample's 10,000 searches, 320,000 bytes and 310,000 digest match the worker.
The near miss correctly rejects a claimed KEEP based on a stale long-condition baseline and
missing short-preflight identity; the stated short arithmetic is labeled unresolved. Both
anchors are clearly fictional. The par answer says its hypothetical report contains exact hashes
and explicitly requires those values in a real report.

The fixed workload and candidate window are plausible from static counts: one comparison launches
10 workers, each with three warmups and one timed 10,000-search batch. No timing claim is inferred
from those counts. Runner readiness remains gated on the actual matching short baseline,
sensitivity record, Task/Plan context and independent checker.

## Source and preservation

The source lock and local Git HEAD identify `memchr-bd6068c` at
`bd6068c30e9074a90c285e47912fa0b047d07597`. The local `src/memchr.rs` hash matches provenance;
the excerpt supports first-match and absence semantics only. The packet identifies the JavaScript
loop as an original adaptation. Its MIT license copy matches `LICENSE-MIT` byte-for-byte, and the
notice is correctly described as a retained case note rather than an upstream NOTICE. The pinned
[source](https://github.com/BurntSushi/memchr/blob/bd6068c/src/memchr.rs)
and [license](https://github.com/BurntSushi/memchr/blob/bd6068c/LICENSE-MIT)
are consistent with these claims.

V3 preservation guard: the exact v3 snapshot SHA-256 is
`09244898caf985fb6e8f8daef750c6c35b6724fa52b731e62fcb13ba5fa9ba5a`. Its manifest and packet
each contain 18 files; every file's byte count and SHA-256 match, with no missing or extra files.
The frozen v3 packet is unchanged.

No packet defect found. Static review only: no candidate, fixture, workload, test, benchmark,
profile or model trial was run.
