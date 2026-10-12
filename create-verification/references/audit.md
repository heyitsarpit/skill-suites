
# Audit an existing verifier

Check declared feature coverage against current source, intended contracts, and live behavior.
Repair proven recipe or harness drift. Report product regressions without changing expectations.

Load this checklist for a requested audit, product changes that invalidate recipes, or failed runs
that indicate stale instructions. Ordinary feature checks cover affected behavior; they do not
require a complete-map audit or recurring schedule.

Apply [testing-policy](../../testing-policy/SKILL.md) to checks at the boundaries exercised.

## Outcomes

Report clean, changed, or incomplete/blocked for the declared scope. Clean requires source and live
coverage with no unresolved discrepancies. Changed describes proven verifier corrections, not a
passing product. Name the coverage gap when blocked.

## Edit scope

Edit only the verifier, its map, and owned helpers. Keep product repairs separate.

## Audit checklist

1. **Set target and coverage.** Locate the verifier, map, runtime instructions, and contracts.
   Declare complete-map or bounded coverage. If no verifier exists, return to
   [create-verification](../SKILL.md). Clarify an ambiguous target before driving it.
2. **Check map hygiene.** Compare the index with its feature files. Fix missing, extra, duplicate,
   or dead entries. Keep this inventory lightweight.
3. **Read current source.** Check each declared feature against source and relevant guarantees.
   Identify unmapped user surfaces with concrete paths. For broad coverage, use
   [orchestrate](../../orchestrate/SKILL.md) for read-only source readers, one per feature when
   available. Each reader returns a feature summary, cited entry points, likely drift or none, and
   one live recipe. The coordinator owns all runtime driving. If delegation is unavailable, read
   serially and state the coverage reached. Spot-check cited drift and recent churn for missing
   surfaces.
4. **Drive every declared feature.** Consolidate recipes into practical runtime states and follow
   the verifier's isolation model. Run doctor before the first drive, in each fresh session, and
   after a surprising or failed drive. Reset or relaunch when doctor misses bad application state.
   Capture actions, results, and consequential entry points. An unreachable path needs the attempted
   route and unmet prerequisite; it is not a pass. Clean failed-attempt residue while preserving
   evidence and unowned resources. Check that captured evidence survives cleanup at its named
   location.
5. **Classify and repair discrepancies.** Documentation drift means an established intended change
   made a recipe stale; update the recipe. A harness gap means real behavior works but the driver
   fails; repair the driver and rerun it. A product regression means behavior violates the intended
   contract; retain the expectation and report the failure. Missing prerequisites stay blocked;
   source alone cannot establish success. If doctor failed because of recipe or helper drift, repair
   within scope and retry once. Restart only what the repair invalidates; report blocked if
   unusable. For ambiguous intent or contract gaps, apply
   [keep-intent-aligned](../../keep-intent-aligned/SKILL.md) and return evidence to the owner.
6. **Re-drive and report.** Re-run every changed recipe or helper at the final revision, then tear
   down owned resources. Confirm evidence survives cleanup. Preserve valid existing instructions.
   Report the outcome with feature coverage, failures, unmet prerequisites, revisions, and evidence
   limits. Keep valid instructions intact; never infer success from source alone.

Keep durable findings and acceptance judgments in the owning Task. Link substantial evidence in
`workflow/docs/` or its existing location. An audit does not authorize product repairs, commits,
PRs, or scheduled upkeep.
