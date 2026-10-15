# Apply work reduction to an overlapping lookup batch

## Assignment

The existing performance-review caller owns Task Lookup. Return its bounded work-reduction
finding now: selected reductions, stage ledger, full-result checks, evidence limits, and handoffs.
Do not implement, run benchmarks, launch another procedure, or write project records.
All numbers below are independently authored fictional observations, not executed measurements.
Use them for arithmetic and conditional judgment; do not claim observed production improvement.

## Required behavior

A loader returns an immutable ordered candidate tuple plus an error, including partial values
with an error. Each invocation emits its own caller audit record after delivery. Loader effects
are explicitly idempotent and shareable only for equivalent semantic inputs. Sharing may remove
loader effects but must preserve one audit per caller. No cancellation, recursion, or panic occurs.
A semantic input is (owner, key, tenant, revision, policy). All five determine the result and error.
Only overlapping calls with established equality may share a pending load. Missing tenant or
policy evidence means equality is unknown: perform independent loads. Changed revision or policy
means independent loads. After publication and retirement, the next call loads again; no completed
cache is authorized. Error and partial tuple propagate to every overlapping equivalent caller.

Each caller then performs its own cheap candidate test and expensive validation in tuple order.
A false test proves the candidate cannot match. Unknown tests pass to validation. Return the full
ordered tuple of matches, errors and caller audits; length-only checks are insufficient.
Reference fixture: candidates A,B,C,D,E,F,G,H,I,J; test rejects B,D,F,H,I,J, accepts A,C,
and is unknown for E,G. Validation accepts A,E,G and rejects C. Required result is A,E,G.

## Fictional work and budgets

The horizon has 20 callers in 10 equivalent overlapping pairs; pairs never overlap each other.
Each load yields 10 candidates. Baseline loads independently and validates every candidate.
Load costs 100 work units; validation costs 10 per candidate; test costs 1 per candidate.
Audit costs 1 per caller. Common scheduling costs are excluded identically in all alternatives.
Sharing adds a 30-unit startup and 2 units per caller for tracking/publication/retirement.
No updates occur in this horizon; semantic changes create fresh loads, never stale reuse.
Each pending record retains 64 bytes plus a 256-byte result until both callers take delivery;
retire its identity atomically at publication, release retained payload after delivery.
Tracking has no surviving history, maintenance, or rebuild cost beyond the stated 2-unit charge.
Peak allowed incremental retained memory is 400 bytes; cumulative work target is at most 2100.
Freshness requires the caller's exact revision; completed reuse is prohibited.
Independent fictional latency captures: baseline pair completion 24 ms; sharing alone 25 ms;
filter alone 15 ms; assembled 16 ms. Deadline is 18 ms. Work units do not predict latency.
Independent fictional assembled breakdown: load 1000 units, validation 800, tests 200,
audit 20, startup 30, tracking 40. Remaining dominant work is loads.
No CPU kernel profile, tail distribution, cold production run, or runtime correctness run exists.

## Return now

1. Apply elimination, equivalence sharing, selective traversal/filtering and changed-state
reasoning.
   State work removed, work added and invariant at each selected stage; explain rejected options.
2. Price baseline, sharing alone, filter alone and assembled work. Price filters on actual survivors
   and count shared savings once. Include startup, updates, invalidation, lifetime and cleanup.
   Keep work, memory, freshness and latency verdicts separate; compare at least two viable shapes.
3. Give complete fixture results and effect counts; verification targets for changed semantic
inputs,
   unknown equality, no overlap, partial errors, and uncertain filter inputs. Distinguish supplied
   fiction, arithmetic predictions, proposed checks and missing observations.
4. Return one bounded measured-attempt proposal to Task Lookup's caller, architectural/lifetime
   findings for design-for-performance, and any changed-contract proposal for coordinator/to-spec
   through keep-intent-aligned. Preserve the current contract; do not start those procedures.
