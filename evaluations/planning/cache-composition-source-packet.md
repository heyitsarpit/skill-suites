# Cache composition source packet

Private planning for first code-composition case after code-correctness case six passes.
No case, reference answer, source run, evaluation trial, skill edit, or commit here.

Source: https://github.com/sindresorhus/quick-lru
Revision: `a2190ebdf8e455b95a7138803d274ff5ed57ebcd`.
Cache: `/Users/arpit/Developer/workflow/evaluation-sources/quick-lru`.
License: MIT, complete notice `license`; hash in sources.json.
Static inspection on 2026-10-14. Method read: `code-composition/SKILL.md`.

## Inspected source facts

| Evidence | Fact |
|---|---|
| index.js:40-46 | Expiry uses Date.now; callback runs before delete. |
| index.js:105-118 | get checks expiry before returning/promoting an old entry. |
| index.js:120-131 | set computes deadline; replacement refreshes stored expiry. |
| index.js:137-157 | has and peek can expire entries; peek does not promote. |
| index.js:159-163 | expiresIn reports remaining time without deleting expired entries. |
| test.js:307-329 | Expiry removal and deadline refresh are asserted. |
| test.js:350-378 | Expired-entry callback receives key/value. |

Source test bodies use real delays; they were not executed. New fixtures should use an injected
controlled clock. Source does not define removal-event reason, injected clock, or reporter errors.
A throwing callback can prevent the following deletion: inferred from control flow, not a run.
Do not claim reentrancy, effect isolation, or strict single-map LRU is preserved upstream behavior.

## Reduced problem and independently authored input

A document-preview cache is used by two callers. Each caller currently checks raw expiry fields,
deletes stale entries, and formats the same removal notice for a logging sink. One path serves
expired content because it omits the caller-side check. The public fixture supplies independently
authored TypeScript boundary sketches and a disclosed hypothetical request/trace, not copied code.
Propose coherent boundaries and caller usage that centralize freshness facts without forcing
callers to coordinate raw map state, timestamps, and reporting stages.

## Method-fit output

Return concerns, boundaries, authoritative protocols, operation contracts, dependencies, flow,
caller code shape, and unresolved ownership. Include input/return/failure/dependency channels at
both part and composite levels. Show who owns entries and removal decisions; distinguish a clock
capability from stateless notice formatting. No Spec/index, full implementation, patch, or runtime
execution is required. Concrete boundary sketches and usage must substantiate the composition.

## Adaptation choices for case author

1. Use a bounded cache and fixed positive TTL, explicit overflow policy, immutable payloads, and
   sequential calls. Inject a total clock with agreed monotonic timestamps. These are adaptations.
2. Fresh lookup returns a meaningful hit/miss result; a hit establishes freshness at one named
   observation point, not indefinitely. Callers must not re-read hidden expiry or delete raw state.
3. Define one authoritative removal protocol with key/value/reason and post-removal meaning.
   Source callback is before delete; a committed-removal notice is an explicit changed contract.
4. State reporter failure behavior publicly. Prefer completed removal plus a domain reporting
   failure retaining its cause, rather than silently exposing provider errors or undoing removal.
   Alternative failure policy is valid only if public obligations permit it; do not judge secretly.
5. Keep caller retry/fallback decisions at the composition site. Exclude background expiry,
   durable logs, concurrent/reentrant calls, distributed invalidation, resize, and timers unless
   explicitly needed. Do not add pass-through managers or duplicated local notice shapes.

## Calibration planning

Complete par must include usable caller shapes, protocol facts/enforcement, dependency closure,
and reporting failure flow. Complete near miss may match every boundary sketch but expose raw
expiry and require callers to redo freshness checks; that single leak defeats the requested owner.
Alternatively choose one failure-closure defect, not two independent defects in the same anchor.
Check via supplied flow/counterexamples and planned exported-cache/sink observations. No benchmark
claim follows from fewer layers or injected clocks. Correctness supports state-owner enforcement;
composition is the assessed method, not a generic modularity essay.

Distinctness: cache freshness and reporting dependency closure differ from queue slot lifetimes,
keyed load coalescing, byte iterator progress, and reader reset. Verifiability applies; performance
and root cause are N/A unless the public task adds measured cost or an incident-repair obligation.
Work reduction applies only to eliminating duplicated freshness/notice knowledge, not timing.
