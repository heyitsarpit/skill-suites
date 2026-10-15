# Hash ring performance source packet

Private planning for first design-for-performance case after diagnose case nine passes.
No case, answer, implementation, source run, trial, benchmark, skill edit, or commit here.

Source: https://github.com/golang/groupcache
Revision: `2c02b8208cf8c02a3e358cb1d9b60950647543fc`.
Cache: `/Users/arpit/Developer/workflow/evaluation-sources/groupcache`.
License: Apache-2.0, complete notice `LICENSE`; hash in sources.json.
Static inspection on 2026-10-14. Read design-for-performance, libraries-kernels,
work-reduction and lifecycle costs; correctness/composition/verification guides read previously.

## Inspected facts

| Evidence | Fact |
|---|---|
| consistenthash.go:28-43 | Sorted positions plus owner map; default hash is CRC32. |
| consistenthash.go:53-61 | Add appends every replica then sorts entire position slice. |
| consistenthash.go:56-58 | Equal-position ownership overwritten by later registration. |
| consistenthash.go:65-80 | First position >= query; wrap to first; empty result is empty string. |
| consistenthash_test.go:25-65 | Injected hash checks exact/between/wrap and post-add change. |
| consistenthash_test.go:94-108 | Get benchmark builds all buckets together before timer reset. |

Add already accepts many keys in one call. Repeated single-key adds are a workload use pattern,
not the only source API. The inspected benchmark excludes construction; no benchmark was run.
Duplicate positions remain in the sorted slice; the map has one last-written owner per position.
Do not claim order independence under collisions from TestConsistency's non-collision examples.

## Reduced public problem framing

A Go shard selector builds a ring from a complete ordered node configuration, then answers many
reads against that immutable generation. Existing caller code registers one node at a time,
re-sorting growing state. A configuration update supplies another complete ordered list.
Propose a performance design for bulk construction and lookup preserving exact outcomes.
Return workload, budgets, cost model, strategy, alternatives, guarantees, and verification targets.
No implementation, Spec/index, live benchmark, or measured speedup is required.

## Independently authored input prerequisites

Supply a synthetic workload distribution and cost ledger explicitly labeled as assumptions/model,
not historical measurements: node counts, replicas, query volume, update frequency, registration
order, cold build versus warm queries, memory units, and position/hash/comparison costs.
Supply independent baseline caller/code sketches and a deterministic position generator or small
position table; no copied implementation, upstream names, private links, or original test examples.
Include collision/duplicate-node cases and queries on/between/above positions. State output parity.
Use nonempty node IDs so the empty-ring sentinel is unambiguous, and an unsigned position domain.
Source converts hash to machine int; an architecture-independent unsigned ordering is adapted.

## Explicit design decisions and public constraints

1. Workload: full generations, many queries, infrequent complete replacements; no mid-build reads.
   Quantify the query/update horizon. Do not assume incremental updates or steady-state-only cost.
2. Cost: repeated Add processes R*N positions but sorts cumulative lengths R, 2R, ..., NR.
   A single batch can construct R*N positions and sort once. Price actual given ledger operations;
   comparison estimates are model predictions, not exact library-sort counts or elapsed latency.
3. Parity: preserve registered-position equality, first >= selection, wrap, empty result, and last
   registration wins at a collided position. Any deduplication must preserve that owner policy.
   Sorting registration records before applying overwrite can change collision ownership.
4. Lifetimes: old immutable generation remains usable until replacement is fully built/published.
   Public memory budget must include old + new + scratch, not just final retained state. State
   failed-build behavior and hash/config preconditions. No mutable ring escapes to readers.
5. Alternatives: use existing batch boundary before new architecture. Compare sort-once with
   ordered incremental insertion or merge only if the workload justifies it. Include construction,
   scratch/copies, retained lookup state, invalidation, replacement, and unchanged query cost.

If a public cost ceiling is required, author must choose attainable model bounds and supply units.
No private grader may impose timing, allocation sizes, platform behavior, or a hidden algorithm.
Numeric speed claims require supplied run evidence; this packet supports predicted work reduction.

## Calibration planning

Complete par prices the full horizon and memory peak, proposes a viable reduction, preserves all
lookup/collision semantics, considers a distinct alternative, and plans parity plus cost checks.
Complete near miss may match all work/budget reasoning but reorder registration before applying
collision ownership. One collided position then chooses the wrong owner despite sorted lookup.
Keep that single semantics defect; do not also omit update cost or claim measured speedup.
Sort-once, stable rebuild, or valid incremental designs can pass if public bounds and parity hold.
Future checks should use model operation counts and complete lookup vectors, with separate cold
build/update and warm-query observations; sampled timing alone cannot establish model parity.

Distinctness: this case prices immutable bulk construction and amortization; it is neither shared
in-flight load suppression nor decoder root-cause diagnosis. Performance design, work reduction,
and verifiability apply. Root cause is N/A: no reproduced incident is supplied.
