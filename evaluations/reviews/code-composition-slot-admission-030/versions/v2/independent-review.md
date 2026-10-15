# Independent review: code-composition-slot-admission-030/v2

**Verdict: revise before approval.** The par answer covers the public task and the
source and method identities check out. The near-miss description is ambiguous about
PromiseLike semantics, the manifest labels this `v2` packet as case version 1, and
three Markdown lines exceed 100 characters.

## Findings

1. **Clarify the early-release near miss.** In `private/reference/near-miss/ANSWER.md`
   lines 24–26, release is described as a completion handler observing the public
   promise adopt the normalized promise, with adoption immediately triggering release.
   Standard promise resolution assimilates a PromiseLike; a handler attached to the
   public promise runs after the adopted result settles. Early release is possible if
   code calls the public resolver with the result and then releases the slot in the
   same turn, without awaiting the normalized result. State that concrete sequence and
   calibrate Gate 1 against it. The packet currently risks teaching that adoption
   itself causes early release.

2. **Fix packet version identity.** `case.json` line 4 says `case_version: 1`, while
   the reviewed packet lives in `v2/`. Set the case version to 2 so the manifest
   identifies the assigned successor.

3. **Wrap the overlong Markdown lines.** In `private/verification-vectors.md`, lines
   3, 8, and 10 are 101, 101, and 102 characters. All other packet Markdown lines are
   at most 100 characters.

## Review checks

- The helper comment in `public/current.ts` lines 12–13 restates the public
  requirement in `public/request.md` lines 12–13. It says admission must retain the
  reservation through settlement, but does not prescribe a helper, callback, or
  implementation technique. This is redundant emphasis, not an additional solution
  leak. The public task remains fair on this point.
- The par answer addresses the requested flow, owner handoff, protocols, operation
  contracts, closure, both caller policies, four public observation sequences,
  boundary review, work-as-data choice, and unresolved ownership. Its settlement
  observer at answer lines 24–28 handles synchronous throws and PromiseLike
  fulfillment or rejection while preserving the caller's cause.
- The rubric's five gates map to public requirements and the pinned composition and
  correctness methods. Gate 4's review dimensions match
  `code-composition/SKILL.md` lines 186–202. The packet defines `active` and `pending`
  as derived immutable snapshots; that interpretation should be made explicit because
  the public request also says not to expose raw counters.
- The single near miss changes one consequential behavior: releasing before adopted
  result settlement. Its retained invariant claims make the failure detectable; they
  do not repair it. The behavior should be described with the concrete resolver/release
  sequence above.
- The duty is bounded to one fixed-capacity queue and four named observation sequences;
  code, tests, benchmarks, and a Spec are expressly excluded. Eight-minute fit remains
  an estimate: no timed candidate or trial was run.

## Identity and provenance

- `source_id` `p-limit-a8a6fbe` matches the pinned source revision
  `a8a6fbec4e0e866d6d779b10889bb4f5567e70eb`, which is also the local checkout HEAD.
- In upstream `index.js`, lines 22–23 reserve capacity before scheduling the queued
  run; lines 36–47 resolve the caller with `result`, await it through fulfillment or
  rejection, and only then release capacity. This supports the public-source analogy.
- The public sketch is marked independently authored. Provenance distinguishes the
  adaptation from upstream behavior and disclaims execution and context-preservation
  claims. The included MIT notice byte-matches the pinned source's `license` file.
- All six method-file SHA-256 pins match the files read for this review. Case JSON and
  method-pins JSON parse successfully.

## Static-review limits

This review used only the assigned v2 packet, its pinned method files, and the exact
pinned p-limit `index.js` and license. No fixture, candidate, benchmark, or trial was
executed. Timing and model adherence therefore remain unmeasured.
