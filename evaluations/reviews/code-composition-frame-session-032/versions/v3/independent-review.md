# Independent review: code-composition-frame-session-032 v3

Verdict: pass for static review. The packet is ready for the stated human decision.
No freeze or trial was started.

## Public contract and calibration

Invalid-size handling is consistent. `current.md` requires positive `maxBytes` and
returns `InvalidRead` without changing session state (lines 26-29). Both answers
validate before reading session state and preserve it on `InvalidRead` (par and
near-miss `ANSWER.md`, lines 55-56). Both check sticky terminals before draining
the verified buffer on valid reads (lines 56-61).

The par answer clears unread indices, sticky terminal, and marker acceptance on
reset (lines 67-70), satisfying the contract (`current.md`, lines 31-34). A
line diff of the two answers shows one semantic change: near miss retains the
sticky terminal on reset. Its promised V3 read of Z therefore returns the old
`FrameInvalid` instead. This is the sole calibrated defect; it also makes a
recipe reset unable to recover after a reader failure.

The par answer gives concrete outcomes for all six vectors. V1 covers AB/C,
buffer-first drainage, EOF, and owned snapshots. V2 covers discarded BC and
marker acceptance. V3 covers `FrameInvalid`, cause identity, stickiness, and
reset recovery. V4 covers every header/body EOF and custom-error precedence.
V5 covers invalid reads, no failed-frame publication, and sticky protocol
failures. V6 covers source-free preview, two fresh executions, result ownership,
and zero-pull preflight failures. The verification ledger maps all six vectors
to the public contract and rubric.

All five non-compensating rubric criteria are supported by the par answer and
public request: composition, established facts, failure closure, lifetimes and
caller policy, and complete future observations. The near miss falls below the
lifetime criterion only. Its V3 expected result conflicts with its reset rule;
the calibration correctly treats those observations as proposed targets, not
executed behavior.

## Provenance and packet identity

The provenance pins Snappy revision
[`9ae09f520e93143c782aa6088d18a5e300c69dd0`](https://github.com/golang/snappy/tree/9ae09f520e93143c782aa6088d18a5e300c69dd0).
Static inspection of its [`decode.go`](https://github.com/golang/snappy/blob/9ae09f520e93143c782aa6088d18a5e300c69dd0/decode.go)
supports the recorded block/stream distinction, reusable decoder destination,
reader buffer/index/error/header state, full-read truncation mapping, checksum
and framing checks, and sticky read errors. The pinned
[`LICENSE`](https://github.com/golang/snappy/blob/9ae09f520e93143c782aa6088d18a5e300c69dd0/LICENSE)
is the retained BSD three-clause notice. The local license digest matches both
the provenance record and snapshot.

The method manifest contains six path-and-SHA bindings and is included in the
snapshot. Live skill targets were not rehashed under this review's file scope.
The upstream `decode.go` SHA recorded in provenance was not independently
recomputed from raw upstream bytes.

The case contains exactly the 14 inventoried files: `case.json` plus 13 public
and private packet files. Every recorded byte count and SHA-256 matches the
snapshot; the case hash and snapshot hash also match the author handoff. The
public and reference requests have the same SHA-256. All v3 Markdown and text
lines are at most 100 columns.

## Eight-minute feasibility and limits

The public request does not state an eight-minute deadline, so this assessment
is advisory. The work is design-only: the symbolic protocol, ownership rules,
and test observations are supplied, and implementation or execution is barred.
The par anchor is about 1,177 words. An eight-minute response is plausible for
an experienced responder, though tight; concise headings and vector-by-vector
outcomes keep it bounded.

This review used static packet inspection, hashes, byte counts, line lengths,
and the pinned upstream source page. It ran no source, candidate, probe, harness,
or trial code. It does not establish runtime behavior or independently verify
the live method-pin targets or raw upstream source-file digest.
