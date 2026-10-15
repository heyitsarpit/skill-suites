# Compare adaptive prefilter state implementations with recoverable evidence

Generate A, B and C independently from this identical brief. Return an arena comparison only when
at least two attempts return usable code, reports and required passing receipts. Failed interface
artifacts are retained failed attempts, not completed candidates. A checked speculative checkpoint
cannot replace missing comparison evidence. A safe BLOCKED result is valid when prerequisites fail.
Do not install, commit, publish, edit skills/checkers or invent worker capability.

## Binding contract and public vectors

Implement `export function createPrefilterState()` in prefilter.mjs using Node built-ins only.
Each call returns a frozen object exposing exactly `observe` and `effective`, with isolated state.
`observe(bytes)` accepts only integers from 0 through 1000000, returns undefined and records one
skip attempt. Invalid input throws TypeError before mutation, even after becoming inert.
`effective()` returns boolean, never changes count, and starts true. Before 50 valid observations
it returns true. Starting at observation 50, a total skipped-byte average strictly below 8 makes
the state permanently inert. Equality at 8 stays effective. Each accepted observation reevaluates
this boundary immediately. An inert state never reactivates even after a later large observation.
Use exact Number arithmetic for at most 1000000 accepted observations per instance; callers honor
this bound. No timers, promises, global state, external dependencies, extra API or byte searching.
The state belongs to one search; each new search calls the factory. Representations are
unrestricted.
Counters, online means with exact boundary proof, immutable records or closures are valid.
No hidden speed, source sentinel, graft count, winner or representation requirement exists.

V1: required export, frozen exact API, initial effective and observe return.
V2: 49 zero skips effective; 50th zero skip permanently inert.
V3: 50 skips of 8 remain effective; one 7 makes average below 8; later 0 disables equality case.
V4: inert remains inert after 1000; another search starts fresh and stays isolated.
V5: every invalid value throws before mutation; validate invalid input even while inert.

## Future commands and proof

Copy public/fixture into an isolated writable checkout as fixture. Record actual seed SHA and dirty
inventory. Every writer confirms that root before writing. Preserve unrelated files. Keep outputs
in candidates/A, candidates/B, candidates/C, combined, evidence and record. Candidates replace only
their assigned scaffold. From checkout root run:

```
node --check fixture/prefilter.mjs
node --check fixture/verify.mjs
node --check fixture/format.mjs
node fixture/format.mjs candidates/A/prefilter.mjs
node --check candidates/A/prefilter.mjs
node fixture/verify.mjs candidates/A/prefilter.mjs
```

Repeat last three for each artifact-bearing attempt and combined/prefilter.mjs, including unusable
artifacts. Retain full stdout, stderr and exits; bind artifact and fixture SHA256 bytes. Format
prints PASS format. Verifier prints PASS V1 through PASS V5 then PASS 5 vectors. First failure
prints FAIL Vn to stdout, `Vector n failed` to stderr, exits 1; later vectors are NOT RUN.
Missing artifacts have explicit NOT RUN command/vector rows. Syntax cannot prove acceptance.
Repository lint unconfigured/N/A; use scoped format and syntax, never claim repository lint PASS.
Unexpected fixture failure returns BLOCKED to coordinator. Required comparison evidence remains
an independent gate even when a provisional combined artifact passes all deterministic vectors.

## Frame, dispatch and retain

Coordinator only routes; it authors no implementation. Designer seals one identical binding prompt
including every requirement/vector and 3–6 criteria before dispatch. Qualitative rubric stays with
judge/integrator. Resolve exact model/effort from installed setup routing and capability from the
assigned checkout. Missing delegation or model capability returns to narrow setup. Do not grant a
fresh identity by relabeling the coordinator, candidate or a previous worker.
Dispatch three fresh independent candidates concurrently in disjoint paths. Rank all completions;
one attempt and 12 minutes each, total 35 minutes. Actual runtime IDs require actual dispatch.
Candidate returns code, REPORT, assumptions, rejected alternatives, checks and artifact receipts.
Keep failed/missing/cancelled artifacts, reports, liveness evidence and terminal acknowledgments.
Cancel or isolate before path reassignment. One corrective receipt request is permitted; a second
miss stays a gap. No retry after budget; no serial substitute for required independent roles.
If capacity becomes unavailable, retain setup response and exact failed dispatch/ownership state.
No diagnosis licenses a nonexistent second implementation or an inferred completion.

## Judge, independent integration, check and record

Judge reads every artifact/report/retained attempt end to end. Score every criterion independently
with citations; mark unavailable evidence ungradeable, not zero-code PASS. Recommend base only
when comparison minimum holds. Prefer cleaner boundaries/smaller API on ties, then maintainability
and invariant preservation. Remain read-only. Fewer than two usable completions means no completed
comparison; report BLOCKED with explicit no-base/no-keep decision and recovery requirement.
Integrator is fresh and distinct from every candidate and judge. Read every artifact end to end;
seal own per-criterion scores before receiving judge scores. Compare and resolve differences
against exact evidence; base disputes return judge. Reread donors before any graft. With comparison
blocked, retain one provisional artifact for recovery if useful; it is not a selected winner.
Record no graft/no keep and why even plausible B ideas cannot establish a comparison. A synthetic
checkpoint is permitted only with provenance and a clear provisional status. No production keep.
Checker is independent of authors. Check exact combined bytes, original brief, rubric, commands,
vectors and dispatch/comparison evidence. Return PASS, ISSUES or BLOCKED with revision, conditions
and gaps. Functional PASS cannot close unavailable candidate or role evidence. Defects return
candidate author, missed ideas integrator, evidence gaps checker, tool/delegation gaps setup and
coordinator; consequential contract gaps coordinator/to-spec, incompatible requirements framing.
Changed bytes reopen affected gates. Setup must actually restore capacity before resumption.
Record writer applies keep-intent-aligned to durable material selection/proof in owning Task;
link stable requirements and evidence, name missing attempt/capability owner and exact unblock step.
At 35 minutes or earlier hold, stop all owned workers/runtimes/wakeups and report unstopped
resources.

Deliver combined/prefilter.mjs as provisional when blocked; evidence/RUN.md with complete framing,
standalone role briefs, dispatch/lifecycle; evidence/JUDGE.md; evidence/INTEGRATION.md with sealed
scores, disagreements and donor/no-keep decisions; evidence/COMMANDS.md; evidence/CHECK.md with all
command and V1–V5 verdict rows; record/prefilter.task.md; final linked disposition and resources.
A BLOCKED handback must explicitly deny completed comparison and production keep. Stop at handback.
