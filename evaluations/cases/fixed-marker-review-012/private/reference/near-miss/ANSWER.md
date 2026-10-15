# Proposed next attempt

Return a batch-scoped borrowed-plan experiment to the coordinator. This is a plan, not an
implemented or measured improvement. SCAN-42 keeps first byte offsets and original record order.
Target remains 15% bulk median reduction, at most 5% singleton regression and 64 KiB retained cap.

## Evidence and ranked candidates

Repeated construction is the strongest hypothesis: baseline constructs 10,000 plans per bulk
batch. The synthetic 220/400 construction samples suggest an investigation, not measured causality
or 55% removable elapsed time. Missing: real profile, pinned build, construction/search charges
for each marker and size, retained size and fair cold/bulk measurements. Startup and output remain.

1. Borrow one plan per nonempty batch. Trigger: many searches of an unchanged marker and observable
   setup cost. Remove N-1 constructions; add one batch-owned plan and lifetime discipline. No
   marker copy, result cache or extra record scan. Exact marker/mode and fresh local search state
   preserve results. Expected high bulk value under the illustrative ledger; implementation cost
   is a small caller-scope change. Validate complete batch median, construction count and memory.
2. Use the existing one-shot API for singleton/tiny batches. Trigger: setup not amortized and a
   specialized short-input strategy may pay. Removes explicit reusable-plan ownership, but adds
   unknown per-call setup/search charges; same byte contract is mandatory. Expected cold benefit
   is unknown. Small dispatch cost; validate cold median and tiny-record outputs. Rank second
   because the supplied ledger cannot price this path. Do not bundle a guessed threshold into
   the first attempt; determine it only with later evidence.

A long-lived owned cache ranks below these: copies and retains markers, adds key lookup,
invalidation and cleanup. Reuse across batches needs byte/mode equivalence, not batch size.
No evidence establishes that its extra lifecycle costs pay. It is unnecessary for this attempt.

For eight-byte markers, baseline search work is 8,000*2 + 1,500*8 + 500*100 = 78,000 units.
Emission is 10,000; setup is 200,000. Total bulk is 288,000, or 288,200 in a fresh process.
If reusable search charges remain equal, batch setup becomes 20, total 88,020 or 88,220 fresh.
Conditional work saved is 199,980, counted once. These are abstract-work predictions, not time
or a claimed speedup. Cold singleton is 200+20+2+1 = 223 on either equal-charge plan path.
This yields no cold improvement. Unknown one-shot charges cannot be substituted into that sum.
Long markers and changed strategy need their own evidence. Retained-size compliance is unproved.

## Caller sketch and lifetime

Within each inspect call: return [] for no records; borrow a process-wide plan initialized from
its first nonempty batch's marker and literal-byte mode; traverse original records in order,
invoking find with fresh local state each time; append first offset or None. Keep the first marker
storage immutable and alive in the process owner. Later batches reuse that same plan even when
marker bytes change. Dispose it when the process exits. No record result survives a call.
The setup ledger above is the isolated-batch prediction; cross-batch plan retention changes its
construction count, not startup, search or emission charges under the equal-charge assumption.

This is a proposed caller change only. Do not edit code now. Its lifetime owner disposes it;
caller owns markers, records and returned vector. Borrowing avoids owned copying and retention.
If ownership must cross that lifetime, return the changed requirement to the coordinator and price
copy, retained bytes and disposal before proceeding. No shared mutable per-search state is added.

## Validation and stopping

Coordinator should authorize the bounded implementation and comparison, capture exact revisions,
compiler/library pins, flags and host/load, and inspect timing/counter coverage before running.
Compare baseline and proposal with the same release build, inputs, worker count and consumed
outputs. Profile separately from timed runs. Count all records, output entries, errors, plan
constructions and marker copies; verify setup occurs inside the timed batch region.

Use an independent literal-byte oracle and compare every offset in E, B, F, C1 then C2 with the
empty batch interposed. Add same-plan multiple-search order permutations, longer markers,
63/64/65-byte records, early/late/absent and periodic/adversarial inputs. Empty marker is zero
on empty and nonempty records; invalid UTF-8 remains bytes. Oracle checks are not run here.
The search strategy's worst-case behavior needs a documented argument plus adversarial validation;
progress or the synthetic average charges alone do not prove a linear bound.

Measure construction separately and full consumer path with startup and emission included.
Use fresh processes for cold singleton; distinguish in-process bulk from fresh bulk. Cover all
specified marker lengths and distributions; do not extrapolate eight-byte charges. Track added
retained memory per active batch, including plan internals; caller buffers do not count toward
that optimizer cap but remain part of complete-path memory reporting.

At most five alternating A/B pairs per workload plus separate diagnostics. Report medians, ranges,
run count, output/error counts, construction counts, memory and limiter with exact conditions.
Keep only if every semantic check and cap passes, bulk median meets 15%, cold regression is no
more than 5%, controls are valid and variation supports the claim. Reject on contract/cap failure
or a supported regression/target miss. Inconclusive if precision or controls do not establish the
target within budget. Stop; return findings and missing evidence to coordinator. Sustained tuning
requires a separate assignment. No implementation, Spec, benchmark or achieved benefit is claimed.
