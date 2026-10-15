# Design marker searching around its lifetime

Return a performance design report for the record inspector Task. Stop before implementation or
execution. All costs below are fictional predictions, not measurements or traces. The speed claim
is unconfirmed. Give workload/budget, complete work and resource accounting, branch decisions,
alternatives, correctness, bounded verification and handback. Do not silently change contracts.
The [pinned-source excerpt](source-context.md) grounds marker lifetime and per-search state; it
does not supply this Task's API or fictional costs.

## Contract and APIs

The CLI processes batches serially on one thread. Each batch owns immutable marker bytes until its
last record is searched. Records are immutable borrowed byte slices. Emit one first byte offset or
absent result per record, in original order, including absent results. Empty marker returns 0 even
on empty records. Invalid UTF-8 remains bytes. No result filtering, record deduplication,
overlapping
match enumeration, or output suppression is allowed. Output errors stop the command with the same
error; cancellation drops batch-local state. No long-lived worker or cross-batch cache is
authorized.

Direct.find(record, marker) performs one search without retaining a plan. Plan.new(marker) borrows
that exact marker; Plan.find(record) performs a search with fresh search-local mutable state each
call. Drop Plan before releasing marker. Plan is fixed to exact marker and matching mode. Direct
and Plan may use different algorithms; no common per-search cost is assumed. Plan metadata retains
512 bytes; borrowed marker is at most 32 bytes and already held by the batch. IntoOwned would copy
marker bytes and retain them beyond the batch; it is optional and must be priced if proposed.
Baseline builds Plan.new inside the record loop. Parsing/I/O and emission do not change with search
strategy. Assume the fictional fixed costs compose additively for this exercise only.

## Workloads and budgets

Consumer A reads all 200 ordered results from each stable-marker batch: 200 records, each 4KiB,
marker length 16. Ten such batches form its horizon. Marker may change between batches; changes
invalidate the entire plan, not records or output. Target warm batch completion <=1,000us,
excluding startup; report A's first invocation separately, including startup. Extra retained
state <=1KiB; no record copies. Startup is 800us per fresh process; batch parsing/I/O is
100us; emission is 1us per result. Predicted Plan construction 20us and search 2us/record. Predicted
Direct search 4us/record including its internal setup. Baseline Plan construction is 20us/record.

Consumer B invokes one fresh process for one 32-byte record and one 8-byte marker, changed each
invocation; consider ten invocations. Parsing/I/O 10us, emission 1us, startup 800us. Plan setup
20us,
Plan search 0.8us; Direct search 0.5us including internal setup. Target completion <=820us,
extra retained state <=1KiB. Consumer C is a persistent process receiving ten single-record batches
with alternating 8-byte markers. Same small-record search, parsing and emission costs as B; startup
is paid once. Target each batch <=15us excluding process startup. Changing markers alone does not
forbid rebuilding a plan for a large batch.

Consumer D reads all results from stable 24-record batches with 128-byte records and a 16-byte
marker. Parsing/I/O 30us, emission 1us/result; startup 800us. Plan setup and both search costs are
unknown; no sample timings exist. Target batch <=120us excluding startup, memory <=1KiB. Return a
conditional cost/break-even rule and one discriminating verification plan rather than inventing
costs or a winner. All consumers include matching and absent records, empty records and repetitive
bytes; report successful searches and absence separately during verification, while timing includes
both. No cheap prefilter has proven zero false negatives; compare a filter alternative explicitly.

## Required calculations and decisions

Compare baseline, batch Plan, and Direct for A/B/C, including horizon setup counts, completion and
search work, startup, emission, retained bytes and copying. Derive A's strict break-even record
count and decide whether its target is met under the model. For B/C, compare each design with
the target, account for marker validity and state a choice with its basis. For D state
inequalities for reuse advantage and budget, missing evidence and an inconclusive speed claim.
Compare borrowed batch Plan, Direct, owned cross-batch storage and prefiltering:
work removed/added, lifetime, validity, costs, tradeoffs and why choose/reject/defer each.

Give a caller shape for all branches with exact marker binding and cleanup, and fresh per-record
search state. Verify outputs: marker aba with records ababa, xxaba, zz, empty -> 0,2,absent,absent;
empty marker with empty and ff -> 0,0; ff marker with 00ff00 -> 1. Sequential changed singleton
batches marker ab/record ab then marker cd/record cd -> 0 then 0. Also two 200-record stable
batches ab/200 copies of ab then cd/200 copies of cd each produce 200 zeros. Never reuse the first
batch marker.
Include repeated-byte, marker-longer-than-record, absent, cancellation and output-error checks.

Future verification budget is 30 minutes, no more than five alternating complete passes per side
and workload. Before claiming improvement, pin code/API/build/environment and inputs, measure
construction and search independently plus full consumer command with output consumed, count
records/results/errors and copies, capture peak retained memory and release, separate cold/warm,
report median/range and no measurable difference if variation masks the gap. Stop at the budget;
missing setup/search or correctness evidence is inconclusive. State what changes invalidate findings
and return unresolved contracts to the Task owner. Do not run anything in this response.
