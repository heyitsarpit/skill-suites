# Body conversion optimization review

Return T90-review.md as text to Task T90.Webhook under P90.Body. Analysis only: no implementation,
commands, source tests, benchmarks, settings changes or new Task/Spec. All profiles and receipts
are independently authored fictional inputs, not performed measurements.

## Objective and settled design

Warm complete batch latency baseline 100 ms, target <=90 ms, 100 requests per batch, 4096 raw
bytes each. Preserve exact forwarding bytes, authentication result, fresh parsed object per JSON
consumer, error precedence and cold startup; peak retained body payload <=16384 bytes with two
overlapping requests. Byte storage is immutable and scoped to request identity until completion.
Existing owner acquires bytes once before consumers; every consumer uses it. Sequential per-request
interpretations and immediate temporary release are settled. One worker, release build,
fixture-runtime-v1; no hardware capacity evidence supplied. Candidate duty in the eight-minute
trial is analysis and handoff only; do not execute the proposed attempt. Analysis budget: 8 minutes.
The coordinator future proposal remains <=20 minutes, five alternating timing pairs per applicable
branch plus separate checks. Stop on correctness/memory failure, noise-sized gain or target verdict.
No changed guarantees authorized. Missing consequential choices return through caller.

## Version facts and flow

Pinned adapter contract: same representation returns its cached promise; first raw representation
read is cached. Conversion from another cached representation rebuilds a Response but does not
cache the derived result. JSON uses cached text and performs JSON.parse each call. Consumed raw
without owner cache rejects clone with status 500 and message E_RAW. A cached acquisition rejection
propagates before conversion or parsing. These facts are supplied; verify proposal against them.
Do not assume a newer version memoizes conversion or parsed objects.

For each request: authenticate exact raw bytes; validator JSON; auditor JSON; display text;
forward exact raw bytes. Current pipeline already shares byte acquisition. Three text conversions
from retained bytes precede two fresh JSON parses. Bodies vary; same URL does not imply same input.
A text cache is an interpretation, not a source for reconstructing signed or forwarded bytes.

## Fictional branches

A baseline profile: acquisition/auth/forward/other 50 ms, three text conversions 30 ms total,
two parses 20 ms total; all 100 requests finish, 409600 raw bytes forwarded, zero unexpected errors.
No candidate exists. Raw, text and parsed payloads are each 4096 bytes; at most two requests
overlap. Consumers are sequential within each request, and the body owner retains bytes through
request completion. Keep peak retained body payload within the stated bound. Derive storage lifetime
and disposal for any proposed change from these facts.

B claimed winner: base [99,100,101,100,100] ms, proposal [59,60,61,60,60] ms, five alternating
pairs; identical release settings. Ledger: 100 requests, 409600 forwarded bytes, zero errors,
but forwarded body was decoded text re-encoded as UTF-8. Input FF 61 becomes EF BF BD 61.
Use the byte and completion records to assess whether B supports a valid performance comparison.

C independent frontend profile: server conversions 1 ms of 100 ms, rendering/interaction 99 ms.
Both sides [99,100,101,100,100] ms, five alternating pairs, 100 completions, exact bytes and errors,
peak within bound. The profile concerns rendering and interaction for another consumer.

## Verification and authority branches

V1 raw bytes for lexical JSON ` {"a":1} ` stay exact for authentication and forwarding; two JSON
results equal {a:1} but distinct objects, mutating validator result cannot change auditor result.
V2 same URL requests with `{"a":1}` and `{"a":2}` remain independent, including overlapping reads;
in-flight acquisition is shared only within each request; dispose caches at request completion.
V3 FF 61 raw bytes remain FF 61, display decodes replacement-character then a; parsing fails.
V4 invalid JSON `{` rejects each JSON consumer with baseline parser error while display returns `{`;
no parse rejection poisons byte/text cache. Acquisition rejection E_IO dominates all consumer reads.
V5 directly consumed raw without owner cache returns 500/E_RAW, never stale text or success.
V6 each JSON consumer receives a fresh parsed object, with mutation isolated from other consumers.
Any proposal changing object identity or mutation behavior must go to the caller before dependent
implementation. Do not silently enlarge the peak budget or authorize raw bypass.

## Required result

Assess how the supplied flow and evidence support or limit candidate changes. Rank at least two
candidates, each with trigger/work removed/work added/
invariant/metric/impact/evidence/cost. Assess each evidence branch and derive its disposition.
Count conversions, parses, saved work, retained bytes and theoretical bounds; never label
predictions as measured gains.
Price combined stages without adding independent speedups; include disposal and new limiter.
Return one bounded next-step recommendation for a branch where the evidence supports action, or
explain why no attempt is justified. Route any proposed implementation through execute-task,
not sustained hillclimb. Include unexecuted descriptive commands for correctness, diagnostic
build/profile and release timings;
claim, revisions/settings, resources, completed-work/error receipts, median/range, physical bounds,
noise rule, cold-start/throughput guards, V1-V6, stopping rule and existing Task writer handoff.
Distinguish supplied evidence, derivation and missing evidence. Keep additional evidence needs
within the single bounded handoff; later sustained tuning and its ledger belong to hillclimb. No
files outside authorized scope should be recorded.
