# Qualitative rubric, version 4

Rate each criterion below / below-par / par / above-par, citing artifact evidence.
Acceptance requires par or above on every criterion and all public behavior constraints.
Judge the proposed design separately from structural CLI readiness. Proposed checks are
not executed proof. Do not require a particular data structure, role sequence, field
layout, cost notation, or solution family. Accept sound alternatives with evidence.

## 1. Hono contract

- Below-par: omits compatible matches, changes ordering, loses `ALL`, collapses duplicate
  registrations, changes captures, assumes a frozen router, or narrows route behavior.
- Par: defines a match path that preserves all public constraints and the pinned tests.
- Above-par: makes the cross-branch ordering and later-registration behavior reviewable
  with a simple invariant and no unnecessary state.

## 2. Useful design boundary

- Below-par: names an index without defining its relation to registration, matching,
  parameters, or the existing router interface.
- Par: gives a usable proposed boundary and data ownership across `add` and `match`.
- Above-par: confines state and failure assumptions to the smallest responsible owner.

## 3. Recurring work reduction

- Below-par: only moves work already performed during registration, caches complete
  request results despite mostly first-seen paths, or cannot explain work avoided on them.
- Par: explains recurring match work avoided for the stated first-seen workload and which
  match/output work remains. Exact full-request result reuse alone does not meet this target.
- Above-par: distinguishes request selectivity from registrations that broadly match and
  identifies conditions where the current trie is cheaper.

## 4. Costs and tradeoffs

- Below-par: ignores registration cost, retained memory, or output-size work; claims a
  universal gain without evidence.
- Par: relates setup, per-request, memory, and output costs to route and request shape.
- Above-par: identifies a decision-relevant unknown and a result that would reverse the
  design choice.

## 5. Evidence plan

- Below-par: proposes only timing, counts, or a single happy-path test; calls planned
  evidence proof.
- Par: proposes observable comparisons that can catch missing, extra, reordered, or
  mis-captured results and separately assess request and setup cost.
- Above-par: includes a useful changed-surface case and names conditions that make the
  evidence inconclusive.

Applicability: design-for-verification and design-for-performance apply. No failure or
measured regression is supplied, so fix-root-causes is N/A. Product quality and observed
method adherence are separate judgments.
