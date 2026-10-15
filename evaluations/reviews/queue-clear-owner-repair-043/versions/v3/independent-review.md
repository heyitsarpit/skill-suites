# Independent review: queue-clear-owner-repair-043 v3

Verdict: **PASS**. The public task makes every score-critical rubric obligation
explicit or directly inferable. I found no blocking calibration or attribution
issue.

The v3 snapshot declares case aggregate SHA-256
`988e354a9d27a1391637b2d29f9a9d43160984f38dc95ed1859d468c60bdd4da`.
All 16 packet file hashes match that snapshot. The snapshot file SHA-256 is
`e8b1b6a8cf5e2dd0e8e3c03215498b89d0272cb5891995023e4b106deac33c4c`.

The public request covers the rubric dimensions directly. E1 is stipulated in
the incident; the request asks for exact inputs, order, failure, causal links,
and evidence limits. The approved opt-in outcome, legacy default, callback
non-invocation, active lifetime, related-path search, ownership, Task handoff,
and design routing are explicit in the public request and incident.

Criterion 4 is adequately public at request lines 13-18: enabled clear is to be
covered with held active work on both fulfillment and rejection; default
compatibility and later work after active settlement are required; gates and
unrun status are explicit. Empty and repeated clear checks are expressly
optional, matching rubric lines 9-11. The par answer supplies those core
targets. Its rejected-active target refers to rejected waiting jobs and later
work; that is a sound continuation of the enabled-clear setup in the preceding
target.

The source attribution is accurate. Provenance binds p-limit to the stated
revision and says the fixture is an independently authored adaptation, not an
upstream defect claim. The pinned source and license hashes match
`source-pins.json`; static source inspection confirms default queue clearing
and opt-in rejection of queued callers while active work is outside the queue.
The public files expose no upstream URL, source identity, or private method
instructions. Publicly stated guarantees are task requirements, not method
leakage.

The reference requests are byte-identical to the public request. The par and
near-miss answers differ only at the intended settlement call: par rejects
waiting callers; near-miss resolves them with `undefined`. The near-miss prose
is otherwise unchanged, so the caller-outcome contradiction is isolated.

All 11 authored Markdown files in the v3 packet have lines no longer than 100
characters. Review was static: no fixture or tests were executed.
