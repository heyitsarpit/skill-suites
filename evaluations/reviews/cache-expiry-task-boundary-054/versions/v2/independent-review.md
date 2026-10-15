# Independent review: cache-expiry-task-boundary-054 v2

**Verdict: BLOCKED**  
Case SHA-256: `aecdc39efd2eef220d064e82e463d232024d486dbeefb7e71118b29f597a7024`  
Snapshot SHA-256: `c874904fa27c5e48a1ad2a7ca7d71acd31d591964c855d5ddb51db8e44c8f05f`

## Findings

1. **F1 — Packet identity fails.** The v2 folder contains `HANDOFF.md`, but the case manifest
   does not list it. `scripts/check-packet.py` stops at the exact-inventory assertion with
   `Uncatalogued or missing case files`. Move the handoff outside the hashed packet or classify
   it as private, update the manifest and hashes, then rerun the validator.
2. **F2 — No v2 par calibration.** The v2 private manifest lists the rubric and vectors but no
   complete v2 par answer or calibration. The root v1 calibration uses rubric v1 and describes
   the former task decomposition. Add a complete par graded under rubric v2 as one supported
   graph, without making its IDs or edges mandatory.
3. **F3 — No v2 near-miss calibration.** No complete v2 near-miss answer or single-defect
   judgment is listed. Add one with a single consequential defect and score every v2 dimension.
4. **F4 — Future product paths are underdetermined.** The request requires naming future product
   paths. TOOLING.md says paths are bounded by the Plan and Task descriptions, but neither names
   product source or test paths; TOOLING.md also says none are supplied. The to-task method says
   not to invent unresolved design. Supply agreed public paths or defer this requirement until
   the product checkout or design establishes them.

## Review results

The v2 public request preserves all three Plan outcomes, the clock callback, the `Date.now`
default, the exact-deadline boundary, paired checks, future commands and evidence, and the
P1.task-only authority. The Plan preserves O1–O3, D1–D3, and C1–C3. The existing T1 assignment
remains fixture context; no v2 public file restores the v1 instruction to reuse T1 for the first
complete get path, split has and refresh into fixed Tasks, or require exact dependency edges.

The rubric is entailed by the public obligations and pinned to the to-task method. It explicitly
accepts supported alternative graphs and does not require a fixed Task ID, count, order, or edge.
The private vectors cover the exact expiry boundary, the Date.now default, replacement refresh,
and graph alternatives.

The pinned quick-lru source at `a2190ebdf8e455b95a7138803d274ff5ed57ebcd` uses `Date.now()` to
compute finite expiry and checks `expiry <= Date.now()` from both `get` and `has`; replacing a key
recomputes its expiry. The public clock callback and Preview paths are explicitly described as
synthetic adaptations, not upstream facts. The source and MIT license hashes match.

All handoff-listed v2 hashes match. The five operational skill pins and planning source pins
match. The current `skills/evaluations/docs/authoring.md` digest differs from its historical pin;
the existing freeze policy classifies evaluation authoring and planning guidance pins as
historical metadata, so this is recorded as a nonblocking note.

## Validation and limits

The standard packet validator was run against the assigned v2 folder and the external snapshot.
It failed because of the unlisted `HANDOFF.md`. The snapshot records the exact current folder
bytes, including that file; it is review evidence only. No `freeze.json` was created.

This was a static case review. No candidate or trial answers, product tools, workflow artifact
CLI, model, harness, workload, or benchmark were run.
