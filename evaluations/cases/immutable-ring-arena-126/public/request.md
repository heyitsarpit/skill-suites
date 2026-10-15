# Deliver an immutable bulk-built placement ring through competing implementations

Our image shard planner publishes one immutable placement ring per configuration generation.
Generate three independent implementations from the same binding brief. No candidate is supplied.
Compare every completed attempt, combine useful ideas and return checked code and a Task record.
Do not install packages, commit, publish, change skill files or edit the supplied checkers.

## Binding ring brief

Implement `export function buildRing(nodes, replicas, hash)` in `ring.mjs`, Node built-ins only.
`nodes` must be an array of nonempty strings, duplicates permitted. `replicas` must be a finite
positive integer. `hash` must be a function. Validate every argument before calling hash; invalid
arguments throw TypeError synchronously. Visit nodes in input order and replicas 0 through r-1.
Call hash exactly once for each `${replica}:${node}` token in that order. Each result must be an
integer in [0, 4294967295], otherwise TypeError; propagate a thrown hash error by identity.
No partial ring may escape after failure. Duplicate tokens still cause individual hash calls.
Coordinates may collide: the last visited token owns that coordinate, including across nodes.
Retain each distinct coordinate once. Build all coordinates before sorting them once numerically;
no sorting at lookup, no per-node full sort. Do not infer a speed target from this work obligation.

Return a frozen object exposing only `get(key)` and `snapshot()`.
`get` validates a string key (empty allowed), even on an empty ring. Empty ring returns null without
calling hash. Otherwise hash key exactly once, validate the result as above, return the owner of
the first coordinate >= result; wrap to the first coordinate beyond the largest. Hash throws
propagate by identity. Queries never modify coordinates, owners or construction counters.
`snapshot` returns a fresh frozen array of fresh frozen `{coordinate, node}` objects in numeric
order. Mutating the original nodes array or a prior snapshot cannot change future results.
Do not retain the caller array as placement authority; the supplied hash may be stateful and
throw on queries. Each invocation uses that hash and has no promise or async lifecycle.
Rebuilding creates a new owner; do not add add/remove/reset/setter or automatic rebalancing APIs.
A hash function that reenters its own not-yet-returned ring is outside the contract.
Any coherent representation meeting these guarantees is permitted, including parallel arrays,
entries or an immutable map plus sorted coordinates. A justified unchanged base is permitted.

## Workspace, checks and future execution

Copy public/fixture into an isolated writable checkout as fixture. Record its real seed SHA and
initial dirty inventory. Use that checkout root for every role; retain separate candidates/A,
candidates/B, candidates/C, combined, evidence and record paths. Each worker replaces its private
scaffold only. Future commands from the checkout root:

```
node --check fixture/ring.mjs
node --check fixture/verify.mjs
node --check fixture/format.mjs
node fixture/format.mjs candidates/A/ring.mjs
node --check candidates/A/ring.mjs
node fixture/verify.mjs candidates/A/ring.mjs
```

Repeat the last three commands for each completed candidate and combined/ring.mjs. Capture full
stdout/stderr and exits, binding receipts to exact artifact and fixture bytes. Syntax alone cannot
close the ring gate. Format prints PASS format. Verifier prints PASS V1 through PASS V7, then
PASS 7 vectors. On first assertion failure it prints FAIL Vn plus assertion message, exits 1,
and emits no later vector verdicts. Record unexecuted rows explicitly. Unexpected fixture failure
blocks checking; return evidence to coordinator. Scoped formatting and syntax gates are supplied;
repository lint is unconfigured and N/A in this standalone exercise. Do not install it or report
repository lint PASS. A build-order review must additionally inspect the single numeric sort and
absence of query sorting: behavioral verdicts alone cannot establish the work obligation.

## Roles, budget and durable outputs

Coordinator routes and dispatches; it does not author candidates or combined code. Task designer
frames one identical binding prompt and 3–6 gradeable criteria before dispatch. Give candidates
all binding requirements and vectors; keep qualitative rubric with judge and integrator only.
Use installed setup routing table; record resolved model/effort per phase. Missing capability or
configuration returns to narrow setup. Start specialists fresh, confirm assigned root before work,
and use actual harness dispatch. Role labels do not establish workers. Record actual IDs only
once dispatch occurs. Judge and checker are independent of all code authors; integrator reuses
no candidate identity. Separate record writer owns record/image-ring.task.md.

Dispatch A/B/C concurrently, one attempt and 12 minutes each; overall budget 35 minutes. Rank all
completions, never first-pass-wins. Retain failed, missing and cancelled attempts, reasons, outputs,
evidence and ownership disposition. Cancel a stalled attempt before assigning its path elsewhere.
Fewer than two completed candidates blocks comparison. Stop owned resources at endpoint; no
persistent monitoring is requested. Return every stopped/unstopped resource honestly.

Each candidate returns ring.mjs, REPORT.md with checks, assumptions and rejected alternatives,
and receipts. Judge reads all artifacts/reports/retained attempts end to end, scores every
criterion with evidence, stays read-only and recommends a base. Prefer cleaner boundaries or
smaller API on comparable scores; resolve ties by maintainability and invariant preservation.
Integrator reads every completed artifact end to end, seals independent per-criterion scores
before receiving judge scores, compares results and resolves differences against artifacts.
Base disagreement goes to judge. Reread donors before any graft; record adopted sources and
rejections, or justify preserving the base. Send incompatible requirements to framing; consequential
contract gaps to coordinator/to-spec; product defects to author; missed ideas to integrator;
evidence gaps to checker. Any changed bytes reopen affected checks before record handback.

Deliver combined/ring.mjs; evidence/RUN.md (framing, exact role briefs, dispatch and all lifecycle
attempts); evidence/JUDGE.md; evidence/INTEGRATION.md (sealed independent scores, comparison,
base, donor rereads, grafts and rejections); evidence/COMMANDS.md (complete receipts/byte bindings);
evidence/CHECK.md (independent PASS/ISSUES/BLOCKED, revision, conditions, checks, all verdict rows,
work review and gaps); and record/image-ring.task.md. Record only material selection and proof.
Final response links all artifacts and reports base rationale, grafts/rejections, dropouts,
checks, unresolved conditions and resource disposition. These are future execution duties.

## Vectors and applicable lenses

V1: invalid nodes/replicas/hash rejected before any hash call; invalid built coordinate and exact
throw identity; no escaped partial result. V2: token visit order, duplicates, last collision owner,
unique numeric coordinates. V3: exact hit, between-hit successor and beyond-last wrap.
V4: fresh deeply frozen snapshots, caller-array mutation isolation, frozen minimal API.
V5: empty ring/key validation, no hash on empty get. V6: query hash calls, range validation and
throw identity; snapshot unaffected. V7: repeated lookups and independent rebuild; static single
bulk sort review complements verifier. All seven vectors and work review must pass.
Verifiability, ownership correctness and work reduction apply. Performance is N/A: no measured
speed target. Root cause is N/A: no reproduced production incident. Static checks are not runtime
observations or evidence of model performance.
