# Independent review: queue-endpoint-checklist-audit-077 v4

**Status: HOLD. Trial readiness: false.**

## Finding

- `public/request.md:3` names `benchmark-checklist` and its linked `explain-the-number`
  principle. Lines 13–23 then publish the exact five-part diagnostic sequence. This discloses
  both the selected skill and the intended method before the task can test skill discovery or
  independent method selection. No step-by-step skill lookup recipe appears, but naming the
  answer directly defeats that boundary. Remove the named skill and principle, and phrase the
  requested audit without prescribing the five-step sequence. Keep the supplied evidence and
  output constraints; align rubric/vectors if the public duties change. No case files were edited.

## Checks

- **Public facts and scope:** The packet labels C077 observations as fictional and separates
  them from the pinned source. The workload contract and ledgers are internally consistent.
  Independently checked 1,200 × 1,000 = 1,200,000 bytes and 1,200 − 12 = 1,188 missing
  callbacks/outputs. The earlier sample medians are both 12 ms with full ranges 2 ms and 4 ms,
  so the stated rule is inconclusive. The later medians are 12 ms and 6 ms with ranges 2 ms and
  1 ms, satisfying the stated gap rule for H's submission interval only; this does not establish
  completed exports. H stops at promise creation, and at 2,000 ms B still has 1,188 unresolved
  promises and lacks 1,188 required objects. E has no B validation result.
- **Source and license:** The local source checkout is at the pinned commit
  `a8a6fbec4e0e866d6d779b10889bb4f5567e70eb`. Both reproduced code excerpts exactly match
  `index.js` lines 32–48 and 77–89. Public and private MIT license copies match the source
  license byte for byte; their SHA256 is
  `5c932d88256b4ab958f64a856fa48e8bd1f55bc1d96b8149c65689e0c61789d3`, matching the v4
  snapshot binding. The Promise-adoption explanation in the par anchor is correct; the near-miss
  contains the intended single error about immediate fulfillment.
- **Rubric and anchors:** All four rubric dimensions are answerable from the public record.
  Calibration accepts equivalent Promise wording and verdicts and does not require calculations
  the prompt excludes. The par and near-miss answers cover the requested evidence; their only
  v3-to-v4 edit removes the same ratio wording.
- **Version integrity:** Recomputed inventories, per-file sizes and hashes, and aggregate hashes
  match the v2, v3, and v4 snapshots. V4's `supersedes` hash matches v3. The public request and
  both mirrored private requests are byte-identical between v3 and v4. The v4 snapshot hash
  matches the authoring handoff. Earlier versions remain intact against their recorded snapshots.
- **Scope:** Only case 077 versions and matching review artifacts, plus the pinned p-limit source
  needed for verification, were inspected. No trial outputs, unrelated cases, or fictional
  commands were inspected or run.

The prompt-disclosure finding blocks trial readiness despite the passing content and integrity
checks.
