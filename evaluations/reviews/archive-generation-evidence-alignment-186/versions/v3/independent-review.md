# Independent review: HOLD

Case: `archive-generation-evidence-alignment-186`, v3.  
Reviewer: `/root/lane_planning/review186_v3`.  
Reviewed: 2026-10-15T09:28:19Z.  
Case aggregate: `ced4229b89fec924e6ec7b5c4ae8705c359dc497f5b71c5be5d8daa2c2a9b658`.  
Review snapshot SHA-256: `6bb379f983900743cef9af7d5f818e939892a3a2a2e86509fa67e03b1f2c06b7`.

## Blocking finding

**B1 — Whole-read outcome is not entailed or calibrated consistently.** Public request duty 4 asks
for “the outcome if one committed generation cannot serve the full read.” Private rubric C5
requires a “defined outcome,” while V5 and the par answer leave that outcome open as a
gate to be decided and checked. The supplied O1/G3 contract rules out mixed-generation results but
does not choose among failing, retrying, or another whole-read behavior. The earlier v2 finding B
supplied a specific exhaustion behavior; v3 removes that recipe from candidate inputs, but the
current prompt and rubric still pressure candidates to invent or infer a concrete policy. The par
answer is calibrated as passing despite not naming one.

Before trial, align the public duty, C5, V5, calibration, and par. The answer-grounded repair is to
ask candidates to preserve this behavior as an open decision and a final validation gate, then score
that explicitly. If a concrete behavior is required, supply its authority or permitted provisional
scope publicly and update the par. Do not leave C5 requiring a hidden policy choice.

## Checks that pass

- The public task is a bounded, useful evidence handoff. It is 235 words; the par and near-miss
  answers are 237 and 242 words. No code, workload, real edit, message, adoption, or acceptance is
  requested.
- V3 public inputs contain no finding B, generation-token recipe, retained-snapshot proposal, or
  exhaustion rule. The fictional `split-51` trace is labeled as supplied evidence, not execution.
  The provisional read-scoped identity in the par is one general direction, explicitly permitted
  by the request, rather than the removed token/retention recipe.
- Pinned source: `github.com/golang/groupcache/groupcache.go`, commit
  `2c02b8208cf8c02a3e358cb1d9b60950647543fc`. Its upstream SHA-256 matches the pin. All five
  selected line spans match exactly. They support the
  stated reference claims about key semantics, local caches, and peer reads; the file labels the
  excerpt as a reference, says gaps are omitted, and disclaims Archive implementation status. The
  included Apache-2.0 license is byte-identical to the license at that commit and matches its pin.
  Synthetic materials are separately scoped CC0.
- C1-C4 map to public duties and supplied records. The near-miss differs from the par only in the
  consequential claim that E4 validates r5; it fails the intended evidence criterion. Both anchor
  requests match the public request byte-for-byte. The authority, T7 pending-work condition, Task
  path, reread, and single-writer requirements are supported by the supplied record and task.
- The method identity mismatch is resolved clearly: revision `83bbf9d...` is historical context
  only, and exact method-file hashes are authoritative. Both current method files match their pins.
- V1's 25-file frozen manifest and aggregate, v2's 19-file manifest and aggregate, and v3's
  19-file manifest, per-file hashes, aggregate, and raw snapshot hash all verify. V1/v2 artifacts
  remain at their original paths; v1 records and reader bytes are unchanged in v2.

## Limits

This was a static review. No fixture, workload, implementation, candidate, or source code was run.
The supplied fictional evidence establishes no Archive runtime behavior, actual writer activity,
repair, adoption, final check, or acceptance. The case remains ineligible for a candidate pair until
B1 is repaired and independently re-reviewed.
