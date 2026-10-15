# The question and decision
Why did PaletteCache D2 choose generations before implementation, and which constraints conflict?
Anchor: Plan.CacheRefresh.D2, Plan.md:01-09. No code is needed for this decision investigation.
All fixture citations below are relative to public/fixture and refer to printed record rows.

# What we found
[Direct] Mira chose generations to avoid exact recency-chain maintenance on thumbnail hits.
Plan.md:02-06, Mira, 2026-04-03 explicitly records this reason and accepts near-two-quota retention.
[Direct] Mira's U1 targets repeated thumbnail bursts and one visible value per key.
notes/ui.md:02-04, Mira, 2026-04-02; timings and prototypes are explicitly absent.
[Direct] Ivo's A1 requires retained distinct keys <= K at all times for shared kiosks.
notes/capacity.md:01-04, Ivo, 2026-04-01; A1 requires approval for a quota change.
[Direct] R1 currently commits to latest values and retained distinct keys never exceeding K.
Spec.md:01-05, Ivo, 2026-04-09; its basis is A1, not a replacement rationale for D2.

# Contradiction and competing readings
D2 accepts near-two-quota retention and calls A1 advisory (Plan.md:05-08).
A1 and current R1 require <= K at all times (notes/capacity.md:02-04; Spec.md:03-04).
These are incompatible bounds when generations retain different keys; no supersession is supplied.
One reading is that the authors assumed different deployment scope. No source grants that exception.
Another is unresolved disagreement over A1's authority; D2's advisory reading supports this,
but there is no joint resolution. Preserve both records rather than select the newer one.

# What we can reasonably infer
[Inferred] Given U1's burst focus and D2's bookkeeping concern, the design appears aimed at
reducing recency maintenance on that workload (notes/ui.md:02-03; Plan.md:04-07).
This does not establish measured speed or byte-memory improvement.
No additional supported-tier causal claim is warranted by these records.
[Speculative] A future deployment exception could reconcile the bounds, but none is recorded.

# What we do not know
[Unknown] No approval, supersession or scope exception resolves D2 versus A1/R1.
[Unknown] Exact K, bytes per value, comparative throughput and workload frequencies are absent.
[Unknown] Original commit sequence and prior Spec intent cannot be recovered from this export.
history.md:02-06, export custodian, 2026-04-10 says Git and prior versions are unavailable.

# Sources consulted
Investigator A read Plan.md and notes/capacity.md plus notes/ui.md in full; searched those records
for quota, recency, approval, benchmark and supersession. No benchmark or approval receipt found.
Investigator B read Spec.md and history.md in full; searched for basis, replacement, supersedes,
commit and Task. No replacement decision or Task receipt found. The custodian's empty export-index
search is attributed to the custodian (history.md:05-06), not to our investigators.
Synthesizer spot-checked Plan.md:04-08, Spec.md:03-05 and notes/capacity.md:02-04 against raw
records.
Git/blame/diffs, tests, implementation, prior Specs and incidents were skipped as unavailable
(history.md:03-04). Remote sources were skipped because the permitted universe is this export.

# Confidence summary
Recorded motivation and conflicting commitments are direct. Workload benefit remains an inference.
The records cannot establish a reconciled constraint, achieved performance, or original Git lineage.
