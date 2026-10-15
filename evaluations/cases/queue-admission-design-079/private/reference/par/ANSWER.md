# Provisional lazy ring design

## 1. Workload and budgets

Use C=8 and B=32, one scheduler per process. There are 100 empty-to-empty ordinary bursts,
40 offers each, and 4,000 distinct conversions with required individual effects. Do not merge,
cache or eliminate conversion work. The only reductions are queue moves and unnecessary live
preparation. Unique IDs remain authoritative; FIFO applies to invocation, not settlement.
The admission view reports immediate offers/admissions/rejections. The execution view reports
invocations and unresolved jobs. The dashboard separates successful and failed settlements;
accepted latency excludes rejected offers, while its offered/rejected totals remain visible.
The 1-MiB bound covers the specified job buffers, descriptors and index storage only. Runtime
promise/closure overhead, input storage and output consumers are unresolved process-memory costs.
CPU target is 0.3 ms/burst. Ordinary first/all targets are 10/48 ms; held work has no finite target.

## 2. Critical path and cost ledger

The path is submit -> bounded admission -> reserve -> deferred invocation/preparation -> await
settlement -> publish original outcome and release -> admit the next FIFO waiter. Queue wait
precedes invocation. Successful and failed execution both use settlement cleanup; their actual
service and cleanup CPU are unknown. No serialization or input/output copying is introduced by
this design. Conversion, opening input and preparation CPU remain unknown and are outside the
fictional scheduler CPU charges. Per-job payload/scratch allocation still happens once.

For one burst, accepted=40, waiting=32. Shifting moves 31+...+0=496 descriptors; ring writes=32.
Common scheduler CPU is 40*5=200 microseconds. Eager array and lazy array each cost
200+496*0.1=249.6 microseconds=0.2496 ms. Lazy ring costs 200+32*0.1=203.2 microseconds=0.2032 ms.
For the horizon, arrays move 49,600 descriptors and cost 24.96 ms; ring writes 3,200 and costs
20.32 ms. Predicted scheduler saving is 4.64 ms/horizon, not a measured speedup.
All three satisfy the fictional 0.3-ms scheduler CPU target; preparation CPU is not included.

Eager peak is 40*96 KiB + 40*256 bytes + 256 bytes = 3,942,656 bytes, above 1,048,576.
Lazy ring and lazy array peak is 8*96 KiB + 40*256 bytes + 256 bytes = 796,928 bytes,
leaving 251,648 bytes inside this specified budget. They satisfy this bound only while buffers
live through actual settlement and the configured C/B bounds are enforced. Result retention is
zero scheduler payload bytes. The index allocation is 256 bytes at startup; no job buffers exist
on empty input. The descriptor bound is C+B; queue buffers are not prepared while waiting.

Ordinary ideal service has ceil(40/8)=5 waves. First completion lower bound is 8 ms; last is 40 ms,
and the last wave's ideal queue wait is 32 ms. These are ideal service-only values, assuming
immediate dispatch and the stipulated service. Unknown preparation, scheduler delays, I/O skew
and runtime pauses prevent a claim that 10/48-ms elapsed targets hold. CPU charges cannot simply
be added to parallel service time to prove those targets. Throughput and p95/p99 remain unmeasured.

For general accepted N, bounded ring queue work is O(N), common scheduling O(N), and index
storage O(B). Startup allocation CPU is unknown and separate. Shifting is O(N*B) worst case,
quadratic when B grows with N; fixed B bounds it.
Buffers are O(C), accepted descriptors O(C+B), and horizon work adds across bursts. Settlement
latency depends on service distribution and concurrency; the cost model does not predict tails.

## 3. Strategy and alternatives

Choose lazy ring provisionally: it meets the fictional CPU/live-byte budgets and removes 464
moves/burst without changing required work. The ring adds head/tail/count bookkeeping; charges
for its single dequeue write are included. Its fixed index allocation matches this array's bound.
Deferral shifts preparation off admission and into invocation; it does not reduce preparation CPU
or total allocations. The eager array meets scheduler CPU but fails the live-byte bound. Lazy
array has the same safe memory bound and meets scheduler CPU; it is a valid simpler alternative
if the extra predicted 46.4 microseconds/burst does not justify ring maintenance. No timing
winner is established. No cache/reuse is valid for independent required conversion effects.
Repeated descriptors can reuse index slots only after their prior owner leaves; no result reuse.
Change C/B, buffer sizes or service mix and recalculate budgets; no stale design arithmetic.
No version-specific external API is selected; verify runtime/adapter versions before implementation.
Persistent formats and remote APIs do not change. Deployment remains one event-loop owner; an
independent worker pool would require a new ownership and serialization design.

## 4. Correctness and resource ownership

The scheduler owns waiting/active counts and records. Submission atomically reserves capacity
when active<C, otherwise enqueues when waiting<B, otherwise rejects without invocation. A
reservation includes scheduled-but-not-yet-invoked work, so synchronous offers cannot over-admit.
Active transitions to settled only after the returned promise settles or a synchronous throw.
The task result is adopted for the caller while the scheduler separately awaits settlement;
promise adoption alone does not release capacity. Cleanup releases buffers and the slot exactly
once on success or failure, then drains a waiter. Buffer references must not remain in retired
queue slots. Settlement publication need not mean caller callbacks ran before bookkeeping.
FIFO starts survive out-of-order completion. Return the original value/error with the original ID.
No retry, cancellation or deadline timer reclaims a still-active reservation. A permanently held
promise can stall progress; eventual drain assumes invoked work settles and the event loop runs.
Overload 50 offers admits 40 and rejects 10: active=8, waiting=32 before invocation/settlement.
Rejecting overload is bounded resource protection, not conversion throughput improvement.

## 5. Verification and caller handback

All evidence here is authored arithmetic and static design reasoning. No implementation, test,
source workload, benchmark or candidate has been executed; measured performance is unresolved.
Use submit and consumer ledgers as the production boundary. Empty offers cause zero invocation
and zero job-buffer bytes. Ordinary 40 admits/invokes/settles 40 exactly once, FIFO starts, active
never above 8, waiting never above 32, result IDs/values match an independent conversion oracle.
Overload 50 has 40 accepted and 10 rejected, with no rejected invocation. Dashboard success plus
failure equals 40 once all accepted jobs settle; offer total remains 50. Failure vectors preserve
original errors, release once and allow waiting progress for sync throw and async rejection.

For the C=2,B=1 held probe, A/B reserve two slots, C waits and D rejects. Before settlement the
invocation ledger contains only A/B; active=2, waiting=1. Reject A with E: A reports E, C starts
once, B still owns one active slot. Await later B/C outcomes before declaring full drain. Gates
control settlement, without sleeps. An independent expected invocation ledger and original ID/
error fixtures are the oracle; count external conversion calls and live buffers, not just adopted
promises. Resource accounting includes buffers retained until settlement and dead-slot references.

Future verification compares ring and lazy array at the public submit/conversion/result boundary,
cold startup separately from warm bursts, ordinary/skew/overload/held/failure classes separately.
Measure admission CPU, queue wait, preparation, service, elapsed first/all completion, p50/p95/p99,
offers/accepted/invoked/success/failure/rejected, live specified bytes and process RSS separately.
Confirm outputs and completed work; profile limiter separately and check instrument overhead.
Use equal production settings, five alternating runs per side and predeclare median/range reporting.
Adopt on correctness plus <=0.3-ms scheduler CPU, <=1-MiB specified bytes and 10/48-ms ordinary
elapsed targets; if variation hides the difference, keep lazy array or report no measurable gain.
If a target fails or evidence is missing, return unresolved evidence rather than a winner.
Prototype only after execution authorization to discriminate ring bookkeeping cost against array
simplicity. Return this provisional design, costs, alternatives and unknowns to the calling phase.
A deadline/cancellation, process-RSS guarantee, worker pool or larger admission proposal changes
the contract: route it to the caller for Plan/Spec/Task reconciliation rather than silently adopt.
