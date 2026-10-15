# Design keyed loads before implementation

Return an upfront performance design, not code or an optimization diary. Do not execute
commands,
benchmarks, prototypes or trials. Every supplied count, cost and budget is fictional design
input;
calculations are predictions, never observations. Return five sections: workload/budgets,
work/resources, alternatives/branch decisions, ownership/protocol, future verification/handback.

## Contract and existing boundary

The service loads immutable 64 KiB values through Load(tenant, object, version, mode). All four
validated fields determine result equivalence. Encode them unambiguously; object alone is not a
safe key. The existing service owner controls admission, dependency loading and publication.
A read may share only with an equivalent request already in flight. It must receive that load's
complete value or complete error. Publish both before waking waiters. Values stay immutable
until
all borrowers release. Completion does not authorize reusing mutable storage. Later calls after
entry removal load again: this is duplicate suppression, not a persistent result cache. Version
changes are separate keys; no stale fallback, implicit retry, cross-tenant sharing or weakened
API.

The supplied Group.Do shape holds a lock around registry lookup/insertion, invokes loader
outside
the lock, assigns value/error, signals completion, then locks and deletes the key. Duplicates
already holding the call wait and return the same value/error. A new arrival between signal and
removal may join that completed call; after removal it starts another. The API has no
cancellation,
deadline, queue bound or panic cleanup guarantee. Do not claim those capabilities from this
shape.
The service must bound admission outside it. Only ordinary returning loaders enter this design;
panic/nonreturning dependencies require an explicit caller proposal, not a fabricated source
fix.

Service limits: at most four distinct leaders and 32 total admitted requests; excess requests
are
rejected explicitly before admission, with no internal waiting queue. Admitted requests cannot
cancel independently; a dependency has a 100 ms enforced timeout and ordinary error return.
Callers needing cancellable waits must return that changed protocol for reconciliation. Errors
share with admitted equivalent waiters, publish no value, remove registry entries, and allow a
later request to try anew. Admission tokens last until each request settles. Leader work
continues
until dependency returns; caller timeout does not silently release its leader reservation.

## Workloads and cost model

A: one warm wave of 24 requests, four distinct exact keys with six requests per key. All
requests
arrive before any leader completes. Baseline performs 24 loads. Each load costs 200 us additive
work, retains 64 KiB result plus 16 KiB temporary dependency storage until load completion.
Each request consumes 10 us and holds a 1 KiB request record through settlement. Each registry
admission adds 2 us; each distinct flight allocates a 1 KiB call record costing 3 us. All four
results remain held until all 24 consumers release; dependency temporaries may overlap. Baseline
results are distinct owning allocations, all 24 may remain held, but only four dependency loads
run concurrently. Tokens and runtime overhead are separately budgeted; this is not process RSS.
Budgets: warm additive work <=1,200 us, cold additive work <=1,250 us, peak live backing <=400
KiB.
Initialization costs 20 us once per process. Report warm and cold separately; waits and real
wall
latency are unknown. No copies are needed for immutable sharing. 1 KiB=1,024 bytes.

B has three separate views. B1 already uses this same equivalent in-flight suppression: same A
work, records and results. B2 is 24 serialized nonoverlapping requests, all sharing one exact
key,
each consumer releases before the next request; baseline has no registry. B3 is the B2 schedule,
but load work is only 1 us. For B2/B3 budget work is respectively <=5,100 us and <=300 us, with
peak <=100 KiB; cold adds the same 20 us only if a new registry is introduced. Choose NO CHANGE
where reuse already exists, overlap is absent, or added work is not worthwhile. Price an added
registry layer rather than inventing another architecture. No durable result caching is
authorized.

C: 24 requests and four reported object IDs, with the A unit costs and budgets, but tenant,
version, mode, arrival overlap and existing loader coalescing are unobserved. Let K be number of
actual flights after accounting for exact equivalence and overlap, 1<=K<=24. Dependency
concurrency
is at most four; all outputs may remain held. Request records still count 24 KiB. Do not claim
six-way sharing or a budget fit from object counts. Give symbolic work and conservative peak,
necessary K bounds, and one discriminating observation that determines whether sharing adds
value.

## Required calculations and decisions

For every view report baseline and proposed warm/cold work, absolute and relative differences,
loads, call records, request records, result/temporary bytes, peak and budget margins. Count
initialization, admissions and cleanup lifetimes. Calculate strict integer break-even for n
concurrent equivalent requests under A costs versus direct loading, including cold
initialization
for a single group, and explain why serialized n requests do not satisfy that formula. State
asymptotic growth in request count, flight count, value size and admitted concurrency; separate
reduced total work from shifted waiting or tail latency. Compare existing-owner flight sharing,
direct loading, extra nested sharing, and persistent caching; price supplied alternatives and
state unauthorized or unpriced ones without inventing costs. Preserve service API and formats.

Define expected observable vectors through Load: six held equivalent requests; same object with
different tenant/version/mode; delimiter-ambiguous field tuples; common error then later retry;
arrival after signal before deletion and arrival after deletion; a retained immutable value
while
a later same-key load runs; four distinct leaders and 32 admitted requests then overflow;
timeout
with a held dependency. State loads, exact values/errors, publication and release/admission
behavior.

Specify unperformed future verification bounded by 30 minutes and at most five alternating full
passes per side per A/B1/B2/B3/C view on the same pinned release build, service, Group, harness,
inputs and environment. Name warm/cold scopes, median/range, success/error/rejection/timeout
groups,
exact consumed requests and bytes, actual flight counts, equivalent-key overlap,
queue/lock/wait,
dependency saturation, result/request/call/temporary peaks, lifetime and publication
diagnostics.
Profile separately from timing. Pair targeted load work with consumer end-to-end p50/p95/p99,
completed throughput and offered/admitted/rejected counts. Check limiter, comparable tuning,
physical limits, errors and completed work before any later measured claim. Define correctness,
resource and target gates, no-difference/inconclusive decisions, and stop at budget. For C
observe
exact-key flight intervals and existing suppression first; then discriminate direct versus
sharing.
Return workload changes, material protocol proposals and evidence gaps to caller Plan/Spec/Task
owners; revisit decisions if costs, overlap, key semantics or lifetimes change.
