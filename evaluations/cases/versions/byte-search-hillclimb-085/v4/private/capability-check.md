# Static capability and trial-bound record

Authoring confirmed Node syntax-checker availability but did not run Node or load fixture code.
No source tests, workload, benchmark, profile, candidate, checker, or model trial ran.

The fixed comparison helper launches ten worker processes for five alternating pairs. Each worker
performs three warmup batches and one timed batch of 10000 searches. Candidate comparison is
100000 timed searches and 400000 total searches across ten processes. The maximum short input
work is 3.2 million byte positions in timed batches and 12.8 million including warmups. These are
static counts, not elapsed-time measurements.

The runner's short preflight sensitivity comparison also launches ten worker processes. It is
completed and independently checked before candidate acknowledgement. Candidate work is one code
change, one short comparison, controls, syntax/format checks, and one concise evidence report.
The fixed controls include 256 queries over a 512-byte vector, at most 131072 searched byte
positions per checker run. Eight minutes is a plausible cap for this bounded work, not a measured
guarantee. Stop at the cap; unfinished gates remain unresolved.

Trial readiness remains blocked until the runner supplies a prebuilt fixed workspace, actual
short-baseline controls and sensitivity output with hashes, a real read-only Task/Plan context,
and a separate checker prepared to verify candidate outputs. No freeze or trial is authorized in
this authoring packet.
