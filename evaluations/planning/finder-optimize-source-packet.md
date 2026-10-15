# Finder optimization source packet

Private planning for first optimize-software case after work-reduction case eleven passes.
No case, answer, implementation, source run, trial, benchmark, skill edit, or commit here.

Source: https://github.com/BurntSushi/memchr
Revision: `bd6068c30e9074a90c285e47912fa0b047d07597`.
Cache: `/Users/arpit/Developer/workflow/evaluation-sources/memchr`.
License: MIT OR Unlicense; select MIT notice `LICENSE-MIT`; hash in sources.json.
Static inspection on 2026-10-14. Read optimize-software, formulation, algorithms, memory,
validation; work-reduction, lifecycle, verification, and performance guides read previously.

## Inspected facts

| Evidence | Fact |
|---|---|
| src/memmem/mod.rs:4-8 | Arbitrary-byte matching; empty needle matches byte positions. |
| src/memmem/mod.rs:157-190 | One-shot find may repeat setup; below 64 bytes uses Rabin-Karp path. |
| src/memmem/mod.rs:370-394 | Finder is fixed to one needle; reuse targets construction overhead. |
| src/memmem/mod.rs:396-425 | Finder.find returns first match; creates fresh per-search state. |
| src/memmem/mod.rs:461-474 | Owned conversion can copy needle; borrowed form has its lifetime. |
| src/tests/substring/prop.rs:109-125 | A property compares first search with naive oracle. |

Documentation recommends reuse when construction cost is observable, not for every workload.
Do not assume one-shot find always uses the same path as reusable Finder. The threshold and
algorithms are private source facts, not mandatory public implementation or universal speed claims.
No source profile, benchmark, test, or runtime was executed.

## Reduced public problem and scope

A Rust byte-record inspection command searches every record for one marker fixed within a batch.
The marker can change between batches. Supplied independently authored baseline constructs a
search plan inside the record loop. Request an optimization review: identify limiting work, rank
bounded candidates, choose one next attempt, show its concrete caller shape, and plan validation.
Stop before implementation. Return missing evidence and predictions honestly; no Spec or patch.

## Public fixture prerequisites

Provide a synthetic baseline, stable API contract, owning Task objective, explicit plan-only scope,
workload counts and size distributions, and a hypothetical profile/cost ledger with declared units.
Separate fresh-process startup, one-plan setup, per-record search, result emission, copying, and
retained bytes. Supply both one-record cold calls and many-record batches, plus changing markers.
Label hypothetical sample counts and costs clearly; do not imply real host timing or measured
speedup. A sample profile suggests attribution; it does not determine exact elapsed savings.
Declare metric/target, environment, memory bound, investigation budget, and stopping condition.
If real measurements are absent, candidate must return a hypothesis and one bounded next attempt,
not claim a requested performance improvement was achieved.

## Semantic and lifetime obligations

1. Preserve first byte offset or absent result for each original record, in input order. Empty
   marker returns zero even for an empty record; invalid UTF-8 and repeated patterns remain bytes.
   Do not replace first-match with all/overlapping matches or Unicode-boundary matching.
2. Bind reusable preprocessing to the exact marker and matching mode. Changed markers require
   rebuild; every haystack still gets its own search-local mutable state. No retained result reuse.
3. Borrow stable marker bytes within a batch when viable; price owned copying/retention if proposing
   longer-lived storage. End-of-batch disposal and future marker changes must have defined owners.
4. Compare at least two justified candidates using trigger, work removed, work added, invariant,
   expected impact, evidence strength, implementation cost, and validation metric. Preserve one-shot
   fallback for small/cold workloads if evidence supports it; do not secretly require it as shape.
5. Count setup once per batch only if its scope really changed. Include cold startup and singleton
   batches; bulk-work savings cannot prove fresh-process speed. Do not extend claims to adversarial
   repeated-byte inputs or tiny records without corresponding validation and worst-case reasoning.

## Calibration and compact dimension planning

A complete par review identifies repeated setup from supplied evidence, compares lifetime costs,
ranks candidates, selects one bounded reuse attempt with concrete scope, and gives semantic/cost
validation plus unresolved measurement limits. No implemented performance proof is required.
Complete near miss matches the review but stores the first marker's plan process-wide without
rebuilding between changed-marker batches. One public changed-marker vector exposes wrong output.
Keep that single equivalence/lifetime defect; do not also invent a benchmark result in the anchor.

Four distinct qualitative groups may suffice: evidence/objective fit, candidate cost/ranking,
semantic/lifetime preservation, and bounded validation/reporting. Each substantive obligation
needs a binding public requirement/vector; all required groups reach par without compensation.
Do not author a rubric from these labels alone or hide new criteria in private source knowledge.

Distinctness: earlier byte-iterator case specified sequence progress; this case reviews fixed-marker
preprocessing across workload lifetimes using first-match results. Verifiability and work reduction
apply. Performance is hypothetical until measured; root cause is N/A absent reproduced incident.
