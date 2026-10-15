# Skill evaluation dataset

[Paused checkpoint](CHECKPOINT.md): current status and unfinished finalization.

167 cases passed independent review and are frozen; to-spec is complete at five of five.
The coverage registry records accepted counts and remaining cases for every skill.
Its case_path/freeze_path fields select current successor versions; original links remain historical.
The authorized four-skill round is complete at five accepted cases per skill.
Other unfinished skills and drafts remain deferred; the historical 210-case ambition is retained.
Sliced commits of accepted evalsets are authorized. The historical authoring round ran no model
trials and made no real skill edits. A separate 2026-10-15 authorization permits diagnostic
comparisons on core-hardening successor cases; it does not authorize installed-skill edits.
Coverage targets five cases per skill; ten is optional. It records authoring, not performance.

## First case: approved, frozen, and independently reviewed

`route-candidate-index-001` is approved and frozen at case/rubric version 2, fixture version 1.
Human approval was granted on 2026-10-14. Its historical
[V2 review PASS](reviews/route-candidate-index-001/v2-review.md) covers an older snapshot.
The exact finalization snapshot passed independent review.
See [the receipt](reviews/route-candidate-index-001/final-review.md).
[Freeze manifest](reviews/route-candidate-index-001/freeze.json) binds all case bytes, source SHA,
and current skill entrypoint/dependency hashes. It is outside the hashed case folder.
Two authorized manual design pilots remain historical evidence with disclosed limitations.
Their local history is outside Git. No runtime or measured-performance proof is established.
See the [coverage registry](coverage.yaml), [trial protocol](docs/trial-protocol.md), and
[diagnostic runner guide](docs/runner.md).

- [Public request](cases/route-candidate-index-001/public/request.md).
- Private [rubric](cases/route-candidate-index-001/private/rubric.md),
  [calibration](cases/route-candidate-index-001/private/calibration.md), and
  [vectors](cases/route-candidate-index-001/private/verification-vectors.md).
- [Source review](reviews/route-candidate-index-001/source-review.md) and
  [rubric review](reviews/route-candidate-index-001/rubric-review.md), including repair rechecks.

Second case: [bounded queue request](cases/bounded-queue-clear-002/public/request.md),
[review](reviews/bounded-queue-clear-002/review.md), and
[freeze](reviews/bounded-queue-clear-002/freeze.json).
Third case: [keyed loads request](cases/keyed-load-retirement-003/public/request.md),
[review](reviews/keyed-load-retirement-003/final-review.md), and
[freeze](reviews/keyed-load-retirement-003/freeze.json).
Fourth case: [byte-marker iterator request](cases/byte-marker-iterator-004/public/request.md),
[review](reviews/byte-marker-iterator-004/final-review.md), and
[freeze](reviews/byte-marker-iterator-004/freeze.json).
Fifth case: [framed-reader request](cases/framed-reader-reset-005/public/request.md),
[review](reviews/framed-reader-reset-005/final-review.md), and
[freeze](reviews/framed-reader-reset-005/freeze.json).
Sixth case: [import lifetime request](cases/import-slot-lifetime-006/public/request.md),
[review](reviews/import-slot-lifetime-006/final-review.md), and
[freeze](reviews/import-slot-lifetime-006/freeze.json).
Seventh case: [preview-cache request](cases/preview-cache-boundary-007/public/request.md),
[review](reviews/preview-cache-boundary-007/final-review.md), and
[freeze](reviews/preview-cache-boundary-007/freeze.json).
Eighth case: [audit Task request](cases/audit-task-frontier-008/public/request.md),
[review](reviews/audit-task-frontier-008/final-review.md), and
[freeze](reviews/audit-task-frontier-008/freeze.json).
Ninth case: [diagnosis request](cases/backreference-copy-diagnose-009/public/request.md),
[review](reviews/backreference-copy-diagnose-009/final-review.md), and
[freeze](reviews/backreference-copy-diagnose-009/freeze.json).
Tenth case: [generation design](cases/hash-ring-generation-cost-010/public/request.md),
[review](reviews/hash-ring-generation-cost-010/final-review.md), and
[freeze](reviews/hash-ring-generation-cost-010/freeze.json).
Eleventh case: [body reductions](cases/request-body-reuse-011/public/request.md),
[review](reviews/request-body-reuse-011/final-review.md), and
[freeze](reviews/request-body-reuse-011/freeze.json).
Twelfth case: [fixed-marker review](cases/fixed-marker-review-012/public/request.md),
[review](reviews/fixed-marker-review-012/final-review.md), and
[freeze](reviews/fixed-marker-review-012/freeze.json).
Thirteenth case: [emitter hillclimb](cases/emitter-phase-hillclimb-013/public/request.md),
[review](reviews/emitter-phase-hillclimb-013/final-review.md), and
[freeze](reviews/emitter-phase-hillclimb-013/freeze.json).
Its executable fixture passes static syntax/interface review only. Future runtime checking and
actual observed candidate activity remain required; complete fictional anchors are calibration.
Fourteenth case: [middleware review](cases/middleware-audit-review-014/public/request.md),
[review](reviews/middleware-audit-review-014/final-review.md), and
[freeze](reviews/middleware-audit-review-014/freeze.json).
Its independent static review passes. No runtime observations or candidate trials are established.
Fifteenth case: [preview-cache runtime](cases/preview-cache-runtime-015/public/request.md),
[review](reviews/preview-cache-runtime-015/final-review.md), and
[freeze](reviews/preview-cache-runtime-015/freeze.json).
Independent static syntax/interface review passes. Fictional reports calibrate method quality;
actual future consumer execution and observed receipts remain required.
Sixteenth case: [arena request](cases/keyed-load-arena-016/public/request.md),
[review](reviews/keyed-load-arena-016/final-review.md), and
[freeze](reviews/keyed-load-arena-016/freeze.json). It covers a bounded supplied-candidate slice;
four later full-method arena cases complete the bounded static set.
Seventeenth case: [premise examination](cases/consumed-body-premise-017/public/request.md),
[review](reviews/consumed-body-premise-017/final-review.md), and
[freeze](reviews/consumed-body-premise-017/freeze.json).
Its supplied synthetic captures support bounded reasoning, not executed reproduction.
Exact forwarding requires original bytes; parsed representation retention is insufficient.
Eighteenth case: [document mode update](cases/document-mode-update-018/public/request.md),
[review](reviews/document-mode-update-018/final-review.md), and
[freeze](reviews/document-mode-update-018/freeze.json).
Original synthetic fixtures require an existing-owner update. Saved and validated is not loaded.
Cases two through eighteen retain reviewed draft labels in case metadata.
External freezes record their promotion.

## Authoring

1. Read [authoring lessons](docs/authoring.md). Record source revision, license, attribution,
   and adaptations. Preserve meaning and license terms; resolve redistribution permission gaps.
2. Author a public packet with context, inputs, and permitted actions.
   Include required output and a stop boundary.
   Exclude evaluation framing and judge materials. Keep provenance, solution families, checks,
   and rubric private. Accept sound unlisted solutions with evidence meeting the same obligations.
3. Obtain independent fidelity, solvability, rubric, and leakage reviews; resolve findings.
4. Use standing human approval after independent review passes. Freeze accepted versions.
   Version later changes; stop only for unresolved requirements or review findings.
5. Bind future results to case/rubric versions and exact skill revision.
   Before execution, establish isolation or disclose that blinding is unavailable.

Frozen method hashes identify the exact reviewed working-tree bytes, which can differ from
contextual committed skill HEAD. The [guidance archive](methods/index.json) maps consumed method
bindings to exact shared snapshots for the captured 167 accepted cases and 18 preserved originals.
Unrelated installed skill edits are excluded from dataset commits. Existing guidance terms remain;
original fixture CC0 grants do not relicense guidance. Future additions extend the archive as needed.
Freeze files can retain authoring/planning pins; the archive maps consumed skill/dependency
instructions and explicit AGENTS guards only.

Public/private directories identify readers; filesystem access does not enforce isolation.
Score skill-specific obligations. Judge product and observed method adherence separately.
Fix principle applicability before judging; record reasons for N/A:

- `design-for-verification`: observable acceptance and proof, broadly applicable.
- `design-for-performance` and `work-reduction`: when workload costs matter.
- `fix-root-causes`: when the packet supplies a reproduced failure.

Candidates need not read or name principle packages solely for grading.

## Paths and coverage

This directory is the portable dataset root. Resolve packet and receipt paths from here.

- [coverage.yaml](coverage.yaml): accepted counts, current version paths and active scope.
  The four-skill round is complete; other unfinished skills and drafts remain deferred.
- [sources.lock.json](sources.lock.json): pinned source revisions, licenses and retained evidence.
  `local_checkout` and absolute author paths are optional provenance/cache hints, not shipped paths.
- `cases/`, `reviews/`, `docs/`: packets, review records, guidance.
Local run history is stored in `../evaluation-runs/`, relative to the skills Git root.
It is not part of the committed dataset. Keep transcripts, snapshots, trial checkouts, and results
outside Git; see the trial protocol for storage requirements.

Nineteenth case: [decoder work audit](cases/decoder-work-audit-019/public/request.md),
[review](reviews/decoder-work-audit-019/final-review.md), and
[freeze](reviews/decoder-work-audit-019/freeze.json).

Accepted [coordination policy case](cases/paired-reference-ownership-120/public/request.md),
[review](reviews/paired-reference-ownership-120/final-review.md), [freeze](reviews/paired-reference-ownership-120/freeze.json).

Accepted [planning case](cases/queue-clear-interview-170/public/request.md),
[review](reviews/queue-clear-interview-170/final-review.md), [freeze](reviews/queue-clear-interview-170/freeze.json).

Accepted [derive-guidance case](cases/shared-work-guidance-220/public/request.md),
[review](reviews/shared-work-guidance-220/final-review.md), [freeze](reviews/shared-work-guidance-220/freeze.json).

Accepted [explain-the-number case](cases/queue-drain-number-070/public/request.md),
[review](reviews/queue-drain-number-070/final-review.md), [freeze](reviews/queue-drain-number-070/freeze.json).

Accepted [build-the-lever case](cases/emitter-trace-recorder-020/public/request.md),
[review](reviews/emitter-trace-recorder-020/independent-review.md), [freeze](reviews/emitter-trace-recorder-020/freeze.json).

Accepted [coordination-policy case](cases/release-review-handback-121/public/request.md),
[review](reviews/release-review-handback-121/final-review.md), [freeze](reviews/release-review-handback-121/freeze.json).
