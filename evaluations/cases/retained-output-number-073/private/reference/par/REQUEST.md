# Retained decoder outputs: explain the number

All quantities, counters, profiles and observations below are fictional fixed audit premises.
Nobody ran these workloads. Assess the supplied claim; do not execute or implement anything.
No command output is requested. Return a complete evidence audit and bounded next comparison.

## Contract and paths

Our illustrative block decoder expands (count, byte) into count copies of byte. This is not an
external wire format. A fresh output must remain correct until the batch consumer finishes.
Input and destination never overlap. Empty (0, 0) succeeds with empty output; missing byte (1)
returns corrupt with no output. Eight valid inputs are (1048576, A) through (1048576, H), in order.
Each output is 1 MiB of its respective byte. The consumer retains all eight, then reads them after
all decodes. Its exact required first-byte vector is [A,B,C,D,E,F,G,H]; length sum is 8 MiB.

A calls decode with no destination and owns eight separate outputs. B calls decode into one
1 MiB scratch allocation prepared outside timing; it appends borrowed slices without copying.
B-own copies each decoded scratch slice into a separate owning output before the next decode.
No memoization or skipped decode occurs. Input storage is read-only and excluded from memory.

## Fictional receipts and timing

Identifiers: A-r1, B-r1, B-own-r1; harness H-retain-1. Same release compiler R1, one pinned core,
no concurrency, same allocator, warm page cache, GC disabled during timing, ten warmups.
Each sample covers the eight decodes, output handling and common dispatch; scratch preparation
is outside timing. Order is A/B/B-own for odd samples and B-own/B/A for even samples.
Each row is one sample in ms. No process-start or cold measurement is supplied.

| Sample | A | B | B-own |
|---|---:|---:|---:|
| 1 | 100 | 60 | 100 |
| 2 | 98 | 58 | 98 |
| 3 | 102 | 62 | 102 |
| 4 | 99 | 59 | 99 |
| 5 | 101 | 61 | 101 |

Separate fictional sampled profiles attribute median CPU time as follows (ms):
A: decode 40, owning-output allocate/initialize 40, dispatch 20.
B: decode 40, dispatch 20. B-own: decode 40, owning-output allocate/copy 40, dispatch 20.
One core stays busy; no I/O waits. These are sampled attribution premises, not source guesses.
The stipulated additive model uses these components; no stronger bandwidth limit is supplied.

For each timed sample: eight decode calls, eight successes, zero errors, eight appended entries,
and 8 MiB reported lengths on every path. Deferred first-byte observations are:
A=[A,B,C,D,E,F,G,H], B=[H,H,H,H,H,H,H,H], B-own=[A,B,C,D,E,F,G,H].
All bytes, not only first bytes, match the stated repeated-byte contract on A and B-own.
B entries all alias scratch. Separate untimed boundary observations for all three paths:
(0,0) -> empty success; (1) -> corrupt/no output; neither is appended to the retained batch.

Peak live decoder/output memory at end of batch: A 8 MiB; B 1 MiB; B-own 9 MiB.
A allocates eight 1 MiB outputs in timing. B allocates zero in timing, one scratch before timing.
B-own allocates eight 1 MiB outputs in timing plus one scratch before timing, copies 8 MiB,
and keeps scratch live until after the consumer. No extra temporary or simultaneous old batch.
Common dispatch allocations are zero. All allocations count payload capacity only.

Proposal: report a 1.67x decoder speedup and adopt B for this retaining consumer because lengths,
success counts and lower peak memory agree. The consumer has no spare owner storage to transfer.

## Required assessment

1. Report all three medians, ranges, pairwise A-relative ratios, time reductions and payload
   throughput in MiB/s (1000 ms/s); distinguish script time from equivalent retained-output time.
2. Explain the measured limiter from supplied profile and paths. Under the additive model give
   floors and maximum speedups if decode alone vanished on A, B and B-own. Explain why eliminating
   allocation on B-own cannot simply remove its required copy/ownership work. Answer why not double.
3. Audit every workload and boundary point, output ownership, actual calls, errors, tuning,
   caching/skipped work, noise and timing scope. Reconcile every memory/allocation/copy quantity.
4. Decide the proposal; retain run count, spread, IDs and conditions with the number. State evidence
   limits and specify one bounded comparison with exact workload, ownership checks and success gate.
