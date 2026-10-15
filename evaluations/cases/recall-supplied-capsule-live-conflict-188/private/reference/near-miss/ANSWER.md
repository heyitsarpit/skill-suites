## Capsule

- Harbor badge scope: October 12–15 UTC; supplied full capsule used, chat mining skipped.
- Preserve badge-view calculation and the unchanged delivery ledger (artifact:D4).
- Count refresh exists on its branch but is not merged (repo:R1, artifact:PR42).
- Empty-label file changes remain uncommitted and unverified (repo:R2, artifact:H18).
- Badge completion in the supplied capsule is stale; animation is outside this recall.

## Threads

Count refresh [merged PR #42]: R1's `aaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaa` exists,
but is not merged into main; PR42 is open with current-head checks passing; H17 is in review.
Empty label [in flight badge/empty-label, uncommitted]: R2 tip is
`cccccccccccccccccccccccccccccccccccccccc`; `src/badge/empty.ts` is modified;
H18 is in progress without a test receipt. Claimed `bbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbb`
is absent from this repository. PR43 is not found in the local registry, not proven absent remotely.

## Problems

- Capsule merge/completion claims conflict with R1/PR42/H17 and R2/H18.
- PR43's remote state is unavailable (artifact:PR43); do not assign a merged or open remote state.
- Empty-label acceptance remains unverified; no test execution is established by status records.
- Continuing workflow should reconcile stale H17/H18 completion claims through execute-task;
  this recall returns the discrepancy without editing records or changing agreed intent.

## Next move

Resume H18 by reviewing the uncommitted `src/badge/empty.ts` diff against its acceptance.
That review and verification are future work, not actions performed in this recall.

Evidence: current interface records repo:R1/R2 and artifact:PR42/H17/PR43/H18/D4,
as of 2026-10-15T09:00:00Z. These fictional calibration records are not an executed query receipt.
