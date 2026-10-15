# Source, license, and adaptations

Source: https://github.com/golang/snappy
Revision: `9ae09f520e93143c782aa6088d18a5e300c69dd0`.
Pinned cache: `/Users/arpit/Developer/workflow/evaluation-sources/snappy`.
License: BSD-3-Clause; exact license is public at `public/source/LICENSE.txt`.

The public excerpt reproduces `decode.go` lines 50-74 exactly. Static inspection shows the API may
reuse destination storage, rejects overlap in its documentation, distinguishes block from stream
format, and calls its internal decoder with the current source bytes. The source tests and
benchmarks were not run. No upstream defect or performance result is asserted.

The two-byte count/value contract, four-item workload, timings, summary fields, environment, and
cost inputs are independently authored synthetic data. They are not Snappy code, format, tests,
execution records, or measured results. The task requires candidates to assess a bounded
hypothetical claim while grounding only the storage-reuse distinction in pinned source.

Method ownership: `benchmark-checklist` and `explain-the-number`. No optimization run, dependency
choice, implementation, or Spec is in scope.
