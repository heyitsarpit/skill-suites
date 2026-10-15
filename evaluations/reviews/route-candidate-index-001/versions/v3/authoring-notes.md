# Authoring notes, route-candidate-index-001 v3

## Change reason

The frozen v2 packet described a synthetic matcher and supplied almost every design
dimension, workload count, and cost category. Its private calibration accepted an ordered
scan, so the case did not establish a candidate-index design decision. The source audit
also found that the old contract was adapted from `LinearRouter`, not the pinned `TrieRouter`.

V3 moves the task to the real TrieRouter match path. It keeps the user outcome explicit,
preserves all-match and ordering semantics, adds the source's mutable-add and pattern
interactions, and leaves candidate representation and evidence shape to the assigned skill.
The prompt requests one static design artifact for repeated matches over varied paths and
methods, with no implementation, role sequence, Plan, Task graph, fixed workload counts, or
numeric cost recipe.

## Source and scope

- Hono source: commit `588ec13fa68ea44fed1b5e1b503341db2bf09d70`.
- Public source copies: `node.ts` and `trie-router.ts`; MIT notice included.
- Public behavior notes are grounded in pinned `node.test.ts` and `router.ts`.
- Source cache checkout: `/Users/arpit/Developer/workflow/evaluation-sources/hono`.
- Case output stays below the 8 KiB preference for authored text and below 12 KiB public.
- The original v2 payload remains byte-for-byte untouched.

## Review intent

The private rubric scores product quality, not naming, layout, or method self-report.
Calibration includes a behaviorally wrong method-bucket merge, redundant precomputation,
and non-prescriptive par-level guidance. Holdouts span order, late registration, captures,
duplicates, and wildcard/custom-pattern overlap. No hidden vector is a new obligation.
