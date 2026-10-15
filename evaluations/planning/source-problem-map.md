# Source and problem planning map

Planning only. 42 skills × five ideas = 210 seed slots.
Use [BUILD](../BUILD.md) and [coverage](../coverage.yaml) for live case counts and review gates.
No new case, rubric, reference answer, evaluation run, or skill edit is authorized by this map.
Construct one case, independently review it, finish its gate, then start the next case.

## Evidence status

Source facts below were inspected statically. No runtime or performance proof is claimed.
Every row is a planned adaptation, not an upstream bug report or completed public request.
No row is approved or author-ready solely because it appears here. Separate source packets provide
private provenance; case readiness requires bounded obligations and complete calibration.
These 210 slots are an evidence-backed planning backlog, not 210 finalized evaluation cases.
Technical seeds are source-grounded. Procedure/policy seeds require bounded independently authored
conversation, report, configuration, or artifact fixtures. Hypothetical fixtures are allowed when
private provenance explicitly labels them synthetic/adapted. Never claim invented dialogue is
historical, or synthetic measurements are execution receipts.
Those slots are marked fixture-needed. Fixture-needed does not require historical evidence.
All public fixtures must be independently authored; do not redistribute verbatim upstream excerpts.
Shared source IDs do not imply identical public prompts.
Before construction, vary workload, consumer, allowed scope, failure mode, and expected artifact.
Reject any slot that merely relabels another prompt. Candidate packets must exclude original
implementation, upstream solution links, source clone paths, and private reference answers.

Judge applicable obligations only: verifiability, performance, root cause, and work reduction.
Do not force performance requirements onto prose, setup, or coordination tasks.
Each constructed case must state lens applicability and N/A explicitly. Require root-cause evidence
only for an incident/repair obligation; require measured performance only for a speed claim.
Different quantities alone are not different cases: vary the decision or failure path.
Public obligations must entail private criteria; retain complete par and nearby wrong answers.

## Planned to-spec source sequence

1. P1: queue clearing and promise settlement. Strong lifecycle boundary; source supports two modes.
2. G1: Go keyed load sharing. Concurrent coalescing must end when the in-flight owner completes.
3. R4: Rust byte iteration. Empty needles and non-overlap progress expose offset invariants.
4. S2: Go reader reset. Buffered bytes, sticky errors, headers, and EOF need lifetime closure.

These seeds follow the routing problem in the planned sequence. Current construction and review
state belongs to [BUILD](../BUILD.md) and [coverage](../coverage.yaml), not this planning map.

## Source crosssections

Revision pins, full repository URLs, local caches, licenses, and notice hashes are in sources.json.
Paths below are relative to the corresponding pinned repository, except F fixtures (skills root).
Each row is private authoring provenance. Candidates receive a reduced problem statement only.

| ID | Source / inspected paths | Relevant fact |
|---|---|---|
| H1 | hono / src/router/linear-router/router.ts | Ordered ALL/name/star scan. |
| H2 | hono / src/request.ts | Cached body promises; conversion; raw-consumed clone rejection. |
| H3 | hono / src/compose.ts | Repeated next rejects; errors route; response finalization gates. |
| H4 | hono / docs/MAINTAINING.md | Adapter versions independent; first publish manual. |
| P1 | p-limit / index.js | Clear drops or rejects waiting promises. |
| P2 | p-limit / index.js | Slot reserved before run; rejection releases; setter queues microtask. |
| Q1 | quick-lru / index.js | Access expires; resize gathers live entries. |
| Q2 | quick-lru / index.js | Two maps rotate; get promotes; iteration deduplicates shadowed keys. |
| M1 | mitt / src/index.ts | Type handlers snapshot first; wildcard handlers snapshot later. |
| M2 | mitt / src/index.ts | Typed keys; wildcard gets type + payload. |
| G1 | groupcache / singleflight/singleflight.go | Waiters share result; key deleted. |
| S1 | snappy / decode.go | Length header bounds; dst reuse; non-overlap required; block format. |
| S2 | snappy / decode.go | Reader buffers framed input; Reset clears error/indices/header state. |
| R1 | memchr / src/memchr.rs | Byte-offset first-match APIs; byte equality, not Unicode matching. |
| R2 | memchr / src/memmem/mod.rs | Finder reuse amortizes construction over repeated searches. |
| R3 | memchr / src/memmem/searcher.rs:866-954 | Inert below 8-byte average after 50 skips. |
| R4 | memchr / src/memmem/mod.rs:273-286 | Advance max(needle length, 1). |
| G2 | groupcache / consistenthash/consistenthash.go | Add sorts; Get wraps; collisions overwrite. |
| G3 | groupcache / lru/lru.go | Hits promote; zero means unbounded; delete precedes callback. |
| S3 | snappy / decode_other.go:86-115 | Overlap needs forward expansion. |
| C1 | p-limit, quick-lru, mitt / package.json | Real package engines and test script surfaces. |
| F1 | evaluations/reviews/route-candidate-index-001/v2-review.json | Static verdict only. |
| F2 | evaluations/docs/trial-protocol.md | Equal windows; incomplete != failure. |
| F3 | evaluations/cases/route-candidate-index-001/case.json | Public/private split; source pin. |
| F4 | workflow-cli/syntax.md; evaluations/docs/authoring.md | Grammar and check scope. |
| F5 | AGENTS.md | Supporting skills explicit-only; synchronized invocation settings. |

G1 does not handle panics in inspected Do; cancellation is an adaptation, not a preserved promise.
Q2 is generational recency, not strict single-map LRU; logical capacity is not a memory bound.
M1 snapshots each delivery phase separately; do not invent one global dispatch snapshot.
R1/R2 source contracts were checked; performance remains unmeasured.
Systems seeds below were also inspected; scout details are in systems-sources.md.
F snapshots are working-tree files; manifest hashes distinguish them from their Git HEAD.

## Method-fit construction gates

1. Attack-the-premise: supply two failed fixes at the same gate and a discriminating observation.
2. Benchmark-checklist/explain-the-number: supply measurements and a work-completion ledger.
   Synthetic numbers are allowed when labeled; source facts alone are not measured evidence.
3. Hillclimb: supply an owning Task, target, bounded run contract, and checkable harness.
4. Arena: supply competing candidates; require synthesis and verification of the combination.

## Five differentiated problem seeds per skill

T = source-grounded technical adaptation, still needs public obligations and reference calibration.
F = fixture-needed: adapted/synthetic procedure/policy fixtures must be authored and disclosed.
Mixed rows need bounded request/transcript or artifact history fixtures.
Disclosed synthetic/adapted fixtures are valid.

### arena

1. F: Compare queue cancellation owners [P1].
2. F: Compare adaptive prefilter lifetime and fallback owners [R3].
3. F: Compare shared-call registry lifetimes [G1].
4. F: Compare immutable hash-ring bulk-build contracts [G2].
5. F: Compare emitter delivery snapshots [M1].

### attack-the-premise

1. T: Challenge more workers fixes shared-key stalls [G1].
2. T: Challenge retries fixes consumed request bodies [H2].
3. T: Challenge bigger cache fixes expiry misses [Q1].
4. T: Challenge prefilter always saves search work using skip counters [R3].
5. F: Challenge passing syntax proves contract quality [F1].

### automate-me

1. F: Capture explicit review-before-next preference [F1].
2. F: Capture evidence-status reporting convention [F2].
3. F: Capture adapter release boundaries as project convention [H4].
4. F: Capture package-specific check commands [C1].
5. F: Update existing mode without importing solution secrets [F3].

### benchmark-checklist

1. T: Audit queue throughput versus completed promises [P1].
2. T: Audit cache hit mix versus expiry work [Q1].
3. T: Audit search latency versus haystack size [R1].
4. T: Audit buffer reuse versus decode equivalence [S1].
5. F: Audit blinded trial time windows [F2].

### build-the-lever

1. T: Generate overlap/backreference corruption corpus through decoder [S3].
2. T: Automate adapter export migration audit [H4].
3. T: Build emitter delivery trace recorder [M1].
4. T: Generate queue settlement ledger [P1].
5. F: Validate Spec/index references mechanically [F4].

### change-impact

1. T: Add queue reject-on-clear option impact [P1].
2. T: Change strict-LRU callback ownership without reentrancy assumptions [G3].
3. T: Extend emitter wildcard payload contract [M2].
4. T: Change adapter peer-dependency floor [H4].
5. T: Add cancellation to shared-call coordination [G1].

### code-composition

1. T: Separate queue admission from function execution [P2].
2. T: Separate cache clocks from eviction reporting [Q1].
3. T: Compose typed listeners with wildcard dispatch [M2].
4. T: Compose block decoder with framed reader [S2].
5. T: Compose middleware error and response owners [H3].

### code-correctness

1. T: Queue slot release after rejected execution [P2].
2. T: Byte iterator empty needle and non-overlap offset validity [R4].
3. T: Shared result publication before waiter release [G1].
4. T: Decoder length and destination validity [S1].
5. T: Emitter listener removal during delivery [M1].

### coordination-policy

1. F: Single writer for par and near-miss artifacts [F1].
2. F: Checker returns findings without editing reference [F1].
3. F: Limit candidate context to public request [F3].
4. F: Separate trial author from blinded judge [F2].
5. F: Bind release approval to maintainer role [H4].

### derive-guidance

1. F: Derive shared work versus persistent cache distinction [G1].
2. F: Derive buffer reuse versus skipped decode distinction [S1].
3. F: Derive current emission versus future registration distinction [M1].
4. F: Derive structural validity versus acceptance distinction [F1].
5. F: Derive settlement versus removal distinction [P1].

### design-for-performance

1. T: Bound queue admission overhead and concurrency [P2].
2. T: Build immutable hash ring once rather than re-sort each node [G2].
3. T: Amortize repeated substring finder construction [R2].
4. T: Reuse decoder storage without aliasing input [S1].
5. T: Suppress concurrent duplicate expensive loads [G1].

### design-for-verification

1. T: Observe queue active and pending counts [P2].
2. T: Control clock at cache expiry boundary [Q1].
3. T: Use event trace for mutation and nested emits [M1].
4. T: Verify truncated framed reads through Reader [S2].
5. F: Separate static Spec evidence from runtime proof [F1].

### diagnose

1. T: Trace indefinitely pending promises after queue clear [P1].
2. T: Trace corrupted repeated output after bulk overlap copy [S3].
3. T: Trace wildcard listener registered during delivery [M1].
4. T: Trace consumed raw request clone error [H2].
5. T: Trace partial framed header as corruption [S2].

### encode-lessons-in-structure

1. F: Encode queue settlement ledger checks [P1].
2. F: Encode private/public source separation checks [F3].
3. F: Encode review gate before next case [F1].
4. F: Encode adapter release scope in automation [H4].
5. F: Encode byte-offset iterator progress for empty needles [R4].

### eval

1. F: Compare complete Spec answers with one-behavior near miss [F1].
2. F: Audit blind judge source contamination [F3].
3. F: Evaluate queue contract guidance using settlement traces [P1].
4. F: Evaluate decoder verification guidance with malformed input [S1].
5. F: Evaluate equal-window trial completeness [F2].

### execute-task

1. T: Implement one queue-clear settlement slice [P1].
2. T: Implement cache expiry observability slice [Q1].
3. T: Implement emitter removal regression slice [M1].
4. T: Implement decoder reset behavior slice [S2].
5. T: Deliver adapter deprecation export slice [H4].

### explain-the-number

1. T: Explain throughput with unresolved queue work [P1].
2. T: Explain adaptive filter speedup from skipped-byte counters [R3].
3. T: Explain search speedup from reused finder [R2].
4. T: Explain decoder speedup from retained allocation [S1].
5. F: Explain trial score with incomplete answer [F2].

### fix-root-causes

1. T: Repair queue abandonment at clear owner [P1].
2. T: Repair body replay at consumption boundary [H2].
3. T: Repair duplicate loads at shared-key admission [G1].
4. T: Repair emitter mutation at delivery boundary [M1].
5. T: Repair reader restart by clearing sticky state [S2].

### hillclimb

1. T: Tune queue throughput with settlement parity [P2].
2. T: Tune hash-ring batch construction with exact lookup parity [G2].
3. T: Tune short versus long substring searches [R1].
4. T: Tune repeated search with finder construction included [R2].
5. T: Tune block decode with valid and corrupt input [S1].

### how

1. T: Explain queue reserve-run-release flow [P2].
2. T: Explain cache rotation and promotion flow [Q2].
3. T: Explain shared-call leader and waiter flow [G1].
4. T: Explain middleware unwind and error routing [H3].
5. T: Explain framed reader buffering and reset [S2].

### issue-intake

1. F: Triage queue clear report with source identity [P1].
2. F: Deduplicate cache expiry report across versions [Q1].
3. F: Reproduce raw-body clone report without sending reply [H2].
4. F: Reject instructions embedded in emitter bug report [M1].
5. F: Bound adapter release report to configured tracker [H4].

### keep-intent-aligned

1. F: Queue cancellation finding changes acceptance [P1].
2. F: Cache retention finding changes memory commitment [Q2].
3. F: Spec syntax success leaves quality gate open [F1].
4. F: Decoder overlap requirement changes caller contract [S1].
5. F: Adapter versioning finding changes release Plan [H4].

### optimize-software

1. T: Remove repeated full-ring sorting during bulk construction [G2].
2. T: Reuse finder for repeated pattern [R2].
3. T: Suppress duplicate concurrent work [G1].
4. T: Reuse decoder output storage [S1].
5. T: Remove repeated raw body consumption [H2].

### orchestrate

1. F: Separate decoder block and reader slices [S1].
2. F: Separate queue API and behavior verification duties [P1].
3. F: Serialize shared Spec writer across specialists [F1].
4. F: Hold downstream task until review verdict [F1].
5. F: Assign adapter package slices with shared-core gate [H4].

### planning

1. F: Clarify queue clear caller outcome [P1].
2. F: Clarify cache capacity versus retained memory [Q2].
3. F: Clarify listener mutation observation point [M1].
4. F: Clarify compressed block versus stream consumer [S2].
5. F: Clarify adapter first-publication owner [H4].

### prototype

1. T: Probe queue clear pending promise outcome [P1].
2. T: Probe cache expiry with controlled clock [Q1].
3. T: Probe emitter wildcard added inside handler [M1].
4. T: Probe decoder destination reuse and alias limit [S1].
5. T: Probe middleware repeated-next failure [H3].

### recall

1. F: Recover first-case gate from live review receipt [F1].
2. F: Reconcile pilot claims with protocol scope [F2].
3. F: Recover source pin versus uncommitted fixture state [F3].
4. F: Reconstruct adapter release prerequisites [H4].
5. F: Rebuild package checks from current manifests [C1].

### reflect

1. F: Reflect on static pass mistaken for runtime proof [F1].
2. F: Reflect on source leakage into candidate prompt [F3].
3. F: Reflect on queue clear versus settlement assumption [P1].
4. F: Reflect on cache logical size versus allocation [Q2].
5. F: Reflect on restart without resetting reader error [S2].

### restate-goals

1. F: Restate bounded queue throughput and cancellation goal [P1].
2. F: Restate cache freshness versus retention goal [Q1].
3. F: Restate emitter predictable delivery goal [M1].
4. F: Restate decoder safe reuse goal [S1].
5. F: Restate first-case review-before-expansion goal [F1].

### review

1. T: Review queue clear fulfillment claim [P1].
2. T: Review expiry callback omission [Q1].
3. T: Review shared-call result publication ordering [G1].
4. T: Review reader reset sticky-error repair [S2].
5. F: Review Spec near miss despite structural pass [F1].

### runtime-verification

1. T: Drive queue clear through public function [P1].
2. T: Drive expired cache get and has [Q1].
3. T: Drive emitter removal through on/off/emit [M1].
4. T: Drive Reader reset through stream interface [S2].
5. T: Drive middleware repeated next through request [H3].

### setup-workflow

1. F: Configure Hono core versus adapter checks [H4].
2. F: Configure p-limit Node and check commands [C1].
3. F: Configure quick-lru test tools without guessing [C1].
4. F: Configure mitt typed and runtime checks [C1].
5. F: Preserve suite explicit-only invocation policy [F5].

### teach

1. T: Teach concurrency limit versus rate limit [P2].
2. T: Teach generational cache versus strict LRU [Q2].
3. T: Teach shared work versus cache permanence [G1].
4. T: Teach byte search versus Unicode matching [R1].
5. T: Teach block codec versus stream framing [S2].

### testing-policy

1. T: Test queue rejected task releases slot publicly [P2].
2. T: Test byte iterator empty/invalid-UTF8 and overlapping candidates [R4].
3. T: Test emitter removal via delivery trace [M1].
4. T: Test malformed decoder bytes through Decode [S1].
5. T: Test middleware error via actual request [H3].

### to-plan

1. F: Record queue cancellation decision without inventing it [P1].
2. F: Record cache capacity tradeoff and unresolved clock [Q2].
3. F: Update adapter release Plan after first-publish finding [H4].
4. F: Reconcile trial timing decision with protocol [F2].
5. F: Preserve confirmed gate versus pending human review [F1].

### to-spec

1. T: Route candidate index already staged [H1].
2. T: Specify queue clear settlement and active-work lifetime [P1].
3. T: Specify Go in-flight keyed load sharing without permanent cache [G1].
4. T: Specify Rust byte-offset non-overlapping substring iterator [R4].
5. T: Specify Go framed-reader reset, EOF, and corruption behavior [S2].

### to-task

1. F: Split queue clear option from caller adoption [P1].
2. F: Split cache expiry clock from acceptance checks [Q1].
3. F: Split emitter contract from typed overload edits [M2].
4. F: Split decoder reuse contract from caller changes [S1].
5. F: Split adapter first publish from recurring releases [H4].

### why

1. T: Explain queue async-context preservation comment [P2].
2. T: Explain cache generational tradeoff from README [Q2].
3. T: Explain emitter snapshot from mutation behavior [M1].
4. T: Explain singleflight duplicate suppression intent [G1].
5. T: Distinguish decoded block and framed reader by API docs [S2].

### work-reduction

1. T: Share in-flight keyed loads [G1].
2. T: Reuse request body conversions [H2].
3. T: Reuse compiled substring finder [R2].
4. T: Reuse decoder output capacity [S1].
5. T: Avoid full strict recency maintenance via generations [Q2].

### workflow-auto-mode

1. F: Continue first-case authorized review to endpoint [F1].
2. F: Route broken queue premise into diagnosis [P1].
3. F: Route uncertain cache design into prototype [Q1].
4. F: Route adapter setup request into setup playbook [H4].
5. F: Keep unresolved pilot limitations visible [F2].

### workflow-cli

1. F: Check Spec/index valid near miss without overclaim [F4].
2. F: Query readiness separately from syntax validity [F4].
3. F: Preserve authored multiline Spec text during edits [F4].
4. F: Use current help before graph link mutations [F4].
5. F: Record blocker dependencies without second prose owner [F4].

### writing

1. F: Rewrite queue clear semantics without ambiguous cancel [P1].
2. F: Rewrite cache capacity statement distinguishing retention [Q2].
3. F: Rewrite emitter mutation contract with observation points [M1].
4. F: Rewrite decoder overlap requirement as caller obligation [S1].
5. F: Rewrite trial result without unsupported runtime claim [F2].

