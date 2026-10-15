# Static manual calibration, version 2

Complete independently authored anchors; private reviewer aids, not model trials or runtime proof.
Independent V2 review passed an older snapshot. Finalization review is recorded separately.
Expected ratings below are author calibration; see the historical review for its receipts.

## Complete par anchor

Read [the complete Spec](reference/par/src/routing/RouteMatcher.spec.txt),
[its index](reference/par/spec.index.txt), and [its public input](reference/par/REQUEST.md).
Prepared ordered scanning is the bounded design; candidate reduction is unnecessary.

| Criterion | Expected | Concrete evidence |
|---|---|---|
| Behavioral fidelity | Par | Exact predicates, ordered duplicates, local own-key captures |
| Contract and flow closure | Par | Shapes, copied frozen ownership, build and match steps |
| Work reduction and rationale | Par | Build-only route parsing; scan; indexed alternative |
| Workload and resource model | Par | N/L/P/K/M/C costs; varied 10/100/1,000 tables; dense overlap |
| Verifiability and evidence limits | Par | Complete-output baseline; literal checks; limits |

Every public guarantee is explicit. Root '/', '//' and '///' remain distinct; no slash normalization
occurs. Repeated names keep their first value. Reserved names are own keys without inheritance.
Global and terminal wildcards use distinct predicates. ALL and duplicate entries retain order.
The scan is linear; route preparation moves to build while request/path/output costs remain.
No numerical gain or runtime correctness is claimed.

## Complete near miss

Read [the complete near-miss Spec](reference/near-miss/src/routing/RouteMatcher.spec.txt)
and [its index](reference/near-miss/spec.index.txt). The public input is identical.
Exactly one match instruction differs: it collapses consecutive request slashes before matching.
Expected behavioral fidelity is below par. Other design material remains identical and eligible.
GET /book with path /book// should return []; normalization incorrectly makes it match.
Root '/' with path '///' should return []; normalization incorrectly makes it match.
The artifact's own retained boundary claims do not repair its contradictory operational mechanism.
Its structural gate passes, illustrating why grammar validity cannot substitute for quality.

## Alternatives and procedure

Conservative method/literal-prefix selection can also meet par. Preserve uncertain candidates,
duplicate ordinals, local captures, slash exceptions and original order before exact checks.
Price selection and merge work against survivors; wildcard-heavy overlap can remove its benefit.
Accept sound unlisted designs; no family automatically earns above par.

1. Read public input alone; require no private facts.
2. Read both complete anchors end to end against all five criteria and public vectors.
3. Confirm the one changed instruction creates the stated public counterexample.
4. Check valid alternative eligibility; separate structure, quality and method adherence.
5. Record independent review before approval; manual calibration is not an actual model trial.

## Structural receipts and materialization

On 2026-10-14, each owned reference root contained src/routing/RouteMatcher.spec and spec.index.
For each root, workflow index and workflow format --write succeeded. Then read-only workflow check
reported 'Repository is valid'; workflow format --check reported formatted artifacts (exit 0).
No routing implementation, application tests, benchmark, solver trial or runtime conformance ran.

Exact temporary materialization also passed both read-only checks (exit 0) on 2026-10-14.
Canonical references now use .spec.txt and spec.index.txt to avoid workspace discovery collisions.
For a repeat grammar check, copy REQUEST.md unchanged into an owned temporary root; materialize
src/routing/RouteMatcher.spec.txt as src/routing/RouteMatcher.spec and spec.index.txt as spec.index.
Run read-only checks there. The index's relative path and all Spec content remain unchanged.
The reference wrappers are private storage; actual solver outputs must be .spec and spec.index.

Case/rubric version 2 changes packaging and timing only; fixture version 1 retains behavior.
Prior pilot snapshots remain immutable. Full case approval was granted on 2026-10-14.
Finalization review must pass before this frozen snapshot is used for further authoring.
