# Review the record scanner's repeated setup

Owning Task SCAN-42: propose one bounded optimization attempt for our Rust byte-record command.
This is a review assignment. Return a plan and caller sketch; stop before implementation, Spec,
execution, benchmarks, dependency changes or an experiment loop. The coordinator owns follow-up.

## Contract and baseline

The batch owns immutable marker bytes and immutable record slices until inspection returns.
Each batch has one exact marker; later batches in the same process can change it. Matching mode is
case-sensitive literal bytes. Return one first byte offset or None per record, in original order.
Empty marker returns Some(0), including on empty records. Invalid UTF-8 is legal. Never normalize,
decode, skip records, return all matches, or retain record results between calls.

The installed search API exposes:

```rust
// Constructor borrows marker; immutable plan has no retained per-record mutable state.
SearchPlan::new(marker: &[u8]) -> SearchPlan<'_>
// Each call starts fresh search-local state, returning the first literal byte match.
SearchPlan::find(&self, record: &[u8]) -> Option<usize>
// Separate one-shot API with the same results. Its strategy may differ on tiny records.
one_shot_find(record: &[u8], marker: &[u8]) -> Option<usize>
```

Independently authored baseline caller:

```rust
fn inspect(marker: &[u8], records: &[&[u8]]) -> Vec<Option<usize>> {
    let mut results = Vec::with_capacity(records.len());
    for record in records {
        let plan = SearchPlan::new(marker);
        results.push(plan.find(record));
    }
    results
}
```

Plan construction is deterministic for marker and matching mode. Borrowed plans are dropped
before marker storage changes or is released. An owned alternative must copy marker bytes and
price that copy, retained storage and disposal. No shared mutable per-search state is permitted.
Records and output storage are caller-owned; optimizer-added retained memory is capped at 64 KiB
per active batch. Empty batches return an empty output and require no plan.

## Objective and evidence

Target: reduce median complete batch elapsed time by at least 15% for the bulk workload, without
more than 5% regression in fresh-process singleton median, preserving every result and the memory
cap. No target is settled by the evidence below. Environment for a later authorized comparison:
Linux x86-64, one worker, release build, same Rust compiler/library pins and flags on both sides.
Coordinator must capture exact pins and host/load before timing; none has been measured here.

Bulk: 10,000 records per batch: 8,000 at 32 bytes, 1,500 at 128 bytes, 500 at 4,096 bytes.
Marker lengths: 0, 1, 8, 32 and 80 bytes in separate batches. Matches include early, late, absent,
and periodic repeated-byte records. Cold: new process, one 32-byte record, eight-byte marker.
Also test empty batches and consecutive batches with different markers.

Synthetic profile illustration: 400 hypothetical samples attribute 220 to plan construction,
100 to record searching, 40 to result emission and 40 to startup. This is invented attribution,
not an observed host profile or an exact elapsed-time decomposition.

Hypothetical work ledger, additive abstract units, not nanoseconds:

| Stage | Assumed charge |
|---|---|
| Fresh process startup | 200 per process |
| Plan construction for eight-byte marker | 20 per plan |
| Search, 32 / 128 / 4,096-byte record | 2 / 8 / 100 per record |
| Result emission | 1 per record |
| Owned marker copy | marker length per copy |
| Borrowed marker copy | 0 |

These charges apply only to the baseline plan strategy and eight-byte marker illustration.
One-shot setup/search charges are unknown. A reusable plan may select a different strategy; its
search costs and retained size need measurement. Do not infer other marker costs or worst-case
search complexity from these numbers. Startup is included once only for a fresh process, never
per record. Preprocessing and complete batch work must be reported separately. Bulk savings
cannot establish cold-start improvement.

## Required review

1. State objective, current limiting-work hypothesis, evidence strength and missing observations.
2. Rank at least two bounded candidates. For each give trigger, work removed and added, invariant,
   expected impact, implementation cost and validation metric. Price lifetime/copy costs; do not
   claim universal reuse gains or multiply overlapping savings.
3. Choose one next attempt. Show concrete caller scope and ownership, including changed markers,
   empty batches and fresh search-local state. Return follow-up to the coordinator.
4. Propose semantic and performance validation: complete outputs, cost counters, cold startup,
   setup and bulk separately; memory, tiny inputs and adversarial repeated bytes. Use fair controls
   and define keep/reject/inconclusive. Budget: one bounded comparison, at most five alternating
   A/B pairs per workload, plus separate diagnostic profiling. Stop on a failed contract or cap;
   stop as inconclusive if controls or measurement precision cannot support the target.

Required semantic checks (hex strings are bytes; offsets are byte offsets):

| ID | Marker | Records in order | Expected |
|---|---|---|---|
| E | empty | empty; ff | Some(0); Some(0) |
| B | ff00 | 61ff0062; ff; empty | Some(1); None; None |
| F | 6161 | 61616161; 626161; 6262 | Some(0); Some(1); None |
| C1 | 61 | 6261; 6262 | Some(1); None |
| C2 | 62 | 6261; 6262 | Some(0); Some(0) |

C1 then C2 run consecutively in the same process. An empty batch between them must return [].
The same plan searching many records must behave like independent fresh searches. Checks are a
minimum: add longer-than-record markers, 63/64/65-byte records and adversarial absent patterns.
Report hypotheses and unresolved evidence. Do not report an achieved speedup.
