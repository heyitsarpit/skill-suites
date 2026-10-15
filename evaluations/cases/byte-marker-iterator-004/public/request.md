# Specify a borrowed byte-marker iterator

A Rust binary-record inspector needs every literal marker location in a record. Records can
contain invalid UTF-8. Design a forward iterator that reports predictable absolute byte offsets
without copying inputs or materializing a result list. No implementation or measured gain is given.

Return one proposed code-adjacent `.spec` and `spec.index` in supported Workflow syntax.
The `workflow` CLI is on PATH. Run `workflow index`, `workflow check`, and
`workflow format --check` in your output root; use `workflow format --write` if needed.
Stop at the contract. Do not implement, run search experiments, install dependencies, or produce
Plans or Tasks. Include Rust caller usage, types/lifetimes, owner state, progress invariants,
operation boundaries, failure assumptions, alternatives, resource costs, and planned checks.
This packet is the complete input. Distinguish proposed checks from executed proof.

## Interface and lifetime

Specify markerOffsets(record: &[u8], marker: &[u8]) producing a Rust iterator of usize offsets.
Both immutable byte slices remain borrowed for the iterator lifetime. The returned type must
encode both borrows; neither input may be freed or mutably accessed while its borrow is active.
Offsets are absolute byte indices into the original record. Do not decode, normalize, or require
UTF-8. Empty inputs and all byte values are valid. No owned inputs or owned iterator variant.

Construction and next must allocate no heap memory and copy neither slice nor a result sequence.
Each iterator owns its private cursor/exhaustion state. Different iterators over the same slices
advance independently. Moving the iterator preserves its state and borrows. Mutation requires
exclusive mutable access to that iterator; concurrent shared next calls are outside scope.
Specify next(&mut self) -> Option<usize>. It returns one match or None; no domain error exists.
Use safe bounded index arithmetic, including at end-of-input; no wrapped or out-of-range access.
Ordinary host failures and unsafe mutation of borrowed inputs are outside scope.

## Matching and progress

For a nonempty marker of length M, each next chooses the smallest start s not before the current
cursor for which record[s..s+M] equals marker. A match must fit completely inside the record.
Return s and advance the next eligible start to s+M. Thus matches are greedy and non-overlapping.
If no match fits, return None and permanently exhaust the iterator.
A marker longer than the record yields no offsets. Do not emit partial suffix matches.

For an empty marker and record length N, return every offset from 0 through N inclusive.
The empty record therefore yields exactly [0]. Emit N once, then permanently exhaust.
The empty-marker path must make progress without adding one past the largest representable index.
Once next returns None, every subsequent call returns None in constant time without searching.
Stopping consumption early must perform no search or output work for unrequested future matches.
Dropping the iterator releases its borrows and state; no external resource cleanup is needed.

## Exact fixtures

| Record bytes | Marker bytes | Complete offset sequence |
|---|---|---|
| [97,97,97,97,97] | [97,97] | [0,2] |
| [97,98,97,98,97] | [97,98,97] | [0] |
| [255,0,255,0] | [255,0] | [0,2] |
| [240,40,140,40] | [40] | [1,3] |
| [7,8] | [] | [0,1,2] |
| [] | [] | [0] |
| [] | [7] | [] |
| [1,2] | [1,2,3] | [] |
| [1,2,3] | [3] | [2] |
| [1,2,3] | [4] | [] |

After each sequence is drained, two more next calls both return None.
The first two fixtures distinguish non-overlap from one-byte advancement after a match.

## Work bounds and planned verification

Typical records have 0 to 4,096 bytes and markers have 0 to 32 bytes. Larger valid slices must
retain the same semantics. These are synthetic design inputs, not measured production data.
Require O(1) construction and O(1) iterator-owned extra space, excluding borrowed input storage.
For complete consumption require at most O((N+1)*(M+1)) work for lengths N/M; a straightforward
candidate-by-candidate byte comparison is acceptable. A linear-time search is optional and needs
its own argument; progress in offsets alone does not prove linear comparison work.
Count byte comparisons, candidate starts, outputs, and post-exhaustion searches separately.
Plan complete-sequence checks, a simple independent exhaustive oracle, empty/end boundaries,
longer-marker misses, invalid UTF-8, independent cursors, early stopping, borrowing constraints,
and adversarial repeated-prefix comparisons. Identify observations that refute the chosen bounds.
No throughput target, speedup claim, benchmark, reverse iteration, or result cache is required.
