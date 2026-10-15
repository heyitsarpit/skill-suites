# Source, license and adaptations

Source: https://github.com/golang/snappy
Revision: 9ae09f520e93143c782aa6088d18a5e300c69dd0.
Private cache: /Users/arpit/Developer/workflow/evaluation-sources/snappy.
BSD-3-Clause LICENSE retained verbatim in source-LICENSE.txt; notice in source-NOTICE.txt.

Static source evidence: decode.go:50-56 permits destination reuse, forbids overlapping input and
handles block format. decode.go:57-69 still invokes decoding after destination sizing. The valid
empty output example is snappy_test.go:171-187. Tests from snappy_test.go:372 check expected bytes
and errors. No source benchmark, test or application was run. This is no upstream defect claim.

Narrow adaptations: the public two-byte count/value contract and D1 pseudocode are independently
authored illustrative data, not Snappy wire format or a translated upstream implementation.
H1/H2 loops, same-size changing inputs, SHA-256 digests, synthetic timing/profile/resource/work
receipts, consumer, identities and candidate defect are authored for audit calibration.
The source contributes only the distinction between storage reuse and per-input decoding, plus
byte/error validation. The case's positive wrong-work evidence does not depend on private source.
No upstream implementation or benchmark data is redistributed; full notice is retained anyway.

Method ownership: benchmark-checklist/SKILL.md and explain-the-number/SKILL.md. All seven questions
are actual duties; no optimization, rerun, hillclimb Task ledger, dependency choice or Spec duty.
Design-for-verification applies to observable calls, errors and output digests. Performance evidence
judgment applies to numeric share and copy/allocation costs. Work-reduction as a design procedure
is N/A: fewer required decode calls are incorrect work, not a proposed design assignment.
Fix-root-causes implementation is N/A: the supplied defective harness mechanism is explained,
not reproduced as an upstream/runtime failure. Public packet contains no source identity or keys.
