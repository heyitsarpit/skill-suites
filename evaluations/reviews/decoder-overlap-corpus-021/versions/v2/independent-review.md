# Independent review: PASS

Reviewed packet `decoder-overlap-corpus-021` v2 for readiness. Case aggregate SHA256:
`b15f9d0a7e3c4647e39659651ae12576777089fef9aabfc7d19ebf8b8353ee17`.
External snapshot SHA256: `397cff3a4a4a3a358cde216048671cca83ed32fd1936d81effe3d2eaeab884bf`.

## Identity and authorization

`check-packet.py CASE SNAPSHOT` passes exact inventory, bytes, aggregate, public/private
separation, and public REQUEST identity. The public request and both anchor REQUEST files are
byte-identical (SHA256 `b5847b61...bf20d`). The README now directs candidates to execute and
report the requested checks; it explicitly says dataset preparation history does not restrict
the task. This resolves the v1 authorization conflict.

The v1-to-v2 diff changes only `case.json`, private calibration/provenance, and the public fixture
README. The public request, fixture code and semantics, rubric, anchor requests, answers, tools,
and evidence inputs are unchanged. The README authorization is the sole candidate-facing change.

## Source, methods, and calibration

The clean Snappy checkout is at pinned revision `9ae09f520e93143c782aa6088d18a5e300c69dd0`.
`decode_other.go` and `LICENSE` match their snapshot hashes. Lines 90-108 use ordinary copy for
disjoint ranges and forward byte-by-byte reads for overlapping ranges, supporting the adapted
corpus rule. The retained BSD-3-Clause license is byte-identical to upstream. All three method
bindings (`build-the-lever`, `design-for-verification`, and `skills/AGENTS.md`) match the snapshot.

The par generator reads newly appended bytes; its fresh nested allocations, ordered records,
exact error/byte comparisons, bounded writes, and mismatch exit status satisfy the public
contract. The near-miss snapshots the seed and pads exhausted reads with zero, producing wrong
overlap and repeat expectations. Its first hand-parity assertion rejects that bug. Both complete
answers label observations as fictional; no execution receipt is represented as actual evidence.

## Task quality and gates

- **Public/private entailment:** PASS. Each rubric dimension maps to public work: tool adequacy,
  an independent hand unit and six expectations, exact audits and injected mismatches, reruns,
  fixed write scope, and actual-versus-predicted reporting.
- **Leakage:** PASS. Source identity, source files, private answers, and authoring guidance remain
  private. The public overlap recipe and expected hand bytes are intentional task inputs.
- **Eight-minute practicality:** PASS by design review, not timed trial. Six small recipes, a
  supplied decoder/adapter, Node built-ins, concrete commands, and compact reference utilities
  make implementation and execution plausible in eight minutes for a capable coding agent.
- **Line lengths:** PASS for authored Markdown; no packet Markdown line exceeds the repository's
  100-character limit. Longer lines in case JSON/reference JavaScript are outside that rule.
- **Candidate privacy:** PASS when staged as directed: public request/fixture, neutral trial
  directions, and assigned methods only. Do not stage private files or authoring handoff.

Only packet identity was executed during this review. Candidate utilities, fixture workloads,
source tests, and benchmarks were not run; actual command outcomes remain for the candidate trial.
The v2 source/provenance registration remains a coordinator follow-up before any freeze, not a
packet repair blocking this independent review.

**Blocking repairs: none.**

Canonical reviewer audit: `/root/lane_verification/review_021_v2`, session
`01a13f33-986d-7941-a917-10b1a94433bf`, gpt-6-luna/xhigh, zero out-of-scope reads;
trace SHA-256 `44979622cd5087eb9f77ad9805280082a138f0e86d95ab80e64b3a171b92d9ad`.
