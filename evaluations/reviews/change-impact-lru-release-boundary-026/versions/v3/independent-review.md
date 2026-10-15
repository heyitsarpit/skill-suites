# Independent review: v3

**Verdict: pass.** The packet is ready for the next review gate. No content blocker found.
This is an independent content review only; no freeze or trial was started.

## Review findings

1. **Public duties and grading boundary:** the public request lists all five outputs and V1–V4,
   gives the fictional approved D2 and prior F1 facts, and distinguishes baseline from proposal.
   The public inventory contains only the request and three fixture files. Expected judgments,
   rubric, calibration and reference answers remain private.

2. **Source fidelity and authority:** the pinned Go source is revision
   `2c02b8208cf8c02a3e358cb1d9b60950647543fc`. Its `Add` update and `Get` promotion are at
   `evaluation-sources/groupcache/lru/lru.go:61-64` and `:78-80`; removal deletes list and map
   membership before the callback at `:106-112`; zero means unbounded at `:25-26,68`. The JS
   fixture is identified as an independent synthetic adaptation. Its matching transitions are
   visible at `public/fixture/lru.mjs:8-29`. The supplied license copy hashes exactly to the
   pinned Apache-2.0 LICENSE; the pinned source tree has no NOTICE file.

3. **D2, F1 and reuse decision:** the answer correctly treats D2 as human-approved for Desk only.
   It supersedes the Desk release-ownership boundary, preserves cache residency and recency, and
   explains why reuse-as-is or extension under the cache-hook owner cannot supply D2's separate
   ReleaseOwner. It rejects the exact microtask-only proposal for both immediate consumers,
   invalidates F1's ownership recommendation, preserves its baseline findings, and avoids a
   whole-cache replacement recommendation. Archive remains under its existing contract.

4. **Five outputs and vectors:** the par answer covers all requested sections. V1 returns 503 with
   A open and no audit before the proposal checkpoint, then closes A and records the baseline
   audit. V2 reports `released=0` with A/B open before that checkpoint, then closes A and records
   the baseline audit. V3 evicts B after `get(A)` promotes A; the resident set is unchanged by the
   proposal, while B's closure/audit is deferred. V4 keeps size 3 and all original and replacement
   leases open with no audit after missing removal and resident update. The answer makes no
   reentrancy claim from deletion order.

5. **Risks, evidence and checks:** V1/V2 failures have likelihood conditional on the stated
   normal, nonmutating callback assumptions, impact, source locations and consumer checks. D2
   Plan/Spec implications, stale F1 and agent-proposed API details are separated from Task
   evidence. Evidence is capped at level 3 and the proposal is explicitly unimplemented. The
   baseline probe imports the supplied consumer exports, checks observable return values, cache
   state, lease flags and audit for every vector, and names `node probe.mjs`. It is explicitly
   unrun. Future proposal compatibility is distinct from D2 owner and completion checks; absent
   implementation/harness is stated without an invented test name or command.

6. **Calibration:** the par anchor instantiates every output, vector and baseline probe. The
   near-miss differs from par by the single operative decision word, `Supersede` → `Extend`; its
   otherwise-correct facts then conflict with that classification. The rubric isolates this
   consequential error in group 1, while the other groups remain at par.

7. **Snapshot and method pins:** the read-only packet checker passed exact inventory, byte counts,
   hashes, aggregate hash and public/reference request identity. All nine method/source bindings
   match current bytes, including the pinned LRU source and license.
   Recorded packet hash: `c08e17f129f477f6bc60c519e0bd09ca3ad76868addef0488d9ab77312a5c949`.

## Advisory

`case.json:9` has a 132-character `private_files` line. All other non-license packet lines are at
most 100 characters. This is a readability-only note, not a review blocker; any reformat would
require rebuilding the packet snapshot.

## Static limits

- No fixture or probe was executed; no runtime, benchmark, candidate or trial evidence was
  collected.
- The compatibility outcomes are source-derived under the stated fixed, normal, nonmutating
  callback and microtask-checkpoint assumptions.
- No D2 implementation, ReleaseOwner, awaited Desk consumers or proposal harness is supplied.
  D2 owner and completion behavior therefore remains unverified.
- No whole-application behavior, callback mutation, callback exception, concurrency, Clear path or
  reentrancy guarantee is established.

## Checks recorded

- Packet identity command passed:

  ```sh
  python3 skills/evaluations/scripts/check-packet.py \
    skills/evaluations/cases/versions/change-impact-lru-release-boundary-026/v3 \
    skills/evaluations/reviews/change-impact-lru-release-boundary-026/versions/v3/snapshot.json
  ```
- Pinned source HEAD matched the recorded revision; its working tree was clean.
- All nine snapshot source bindings matched their current file hashes.
- Apache license copy matched the pinned LICENSE hash.
- Static line-length scan found only the advisory above, excluding the canonical license text.
