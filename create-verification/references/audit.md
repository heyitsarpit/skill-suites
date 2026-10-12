# Audit an existing verifier

Check declared feature coverage against current source, intended contracts, and live behavior.
Repair proven recipe or harness drift. Report product regressions without changing expectations.

Load this checklist for a requested audit, product changes that invalidate recipes, or failed runs
that indicate stale instructions. Ordinary feature verification checks affected behavior; it does
not require a complete-map audit or recurring schedule.

Edit only the selected verifier, map, and owned helpers. Product repairs are separate work.
Apply [testing-policy](../../testing-policy/SKILL.md) to the actual boundaries exercised.

## Audit checklist

1. **Set the target and coverage.** Locate the verifier, map, runtime instructions, and contracts.
   Declare complete-map or bounded coverage. If no verifier exists, return to
   [create-verification](../SKILL.md). Clarify an ambiguous target before driving it.
2. **Reconcile source and recipes.** Check the map for missing, duplicate, or dead entries.
   Read current source and relevant guarantees. Identify unmapped surfaces with concrete paths.
   For broad coverage, use [orchestrate](../../orchestrate/SKILL.md) for read-only feature readers.
   They return entry points, cited drift, and live recipes; the coordinator owns runtime driving.
   If delegation is unavailable, read serially and state the coverage actually reached.
3. **Drive every declared feature.** Consolidate recipes into practical runtime states and follow
   the verifier's isolation model. Doctor before driving and after surprising failures; reset or
   relaunch when health checks miss bad state. Capture actions, results, and consequential entry
   points. An unreachable path needs the attempted route and unmet prerequisite; it is not a pass.
   Clean failed-attempt residue while preserving evidence and unowned resources.
4. **Classify and repair discrepancies.** Compare source, intended contracts, and observed behavior.
   Documentation drift means an established intended change made a recipe stale: update the recipe.
   A harness gap means real behavior works but the driver fails: repair the driver and rerun it.
   A product regression means behavior violates the intended contract: retain the expectation and
   report the failure. Missing prerequisites stay blocked; source alone cannot establish success.
   For ambiguous intent or contract gaps, apply
   [keep-intent-aligned](../../keep-intent-aligned/SKILL.md) and return evidence to the owner.
5. **Re-drive and report.** Re-run every changed recipe or helper at the final revision, then tear
   down owned resources. Confirm evidence survives cleanup. Preserve valid existing instructions.
   Report clean, changed, or incomplete/blocked for the declared scope. Clean requires source and
   live coverage of that scope with no unresolved discrepancies; changed does not imply a passing
   product. Include coverage, failures, unmet prerequisites, revisions, and evidence limits.

Keep durable findings and acceptance judgments in the owning Task. Link substantial evidence in
workflow/docs/ or its existing location. An audit does not authorize product repairs, commits,
PRs, or scheduled upkeep.
