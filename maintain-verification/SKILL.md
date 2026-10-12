---
name: maintain-verification
description: >-
  Audit an existing local verification skill against current source, contracts, and live behavior.
  Repair proven recipe or harness drift within scope; report product regressions separately.
  Use when verification instructions or a feature map may have become stale.
disable-model-invocation: true
metadata:
  kind: procedure
---

# Maintain verification skill

Cover every feature in the declared audit scope from source and live execution.
Only edit the selected verification skill, its map, and owned helpers. Product repairs are separate
work.
Use [testing-policy](../testing-policy/SKILL.md) to judge the checks and their actual boundaries.

## Audit and repair

1. Locate the skill, map, contracts, and runtime instructions. Clarify the target if ambiguous.
   If none exists, use [create-verification](../create-verification/SKILL.md).
   Declare complete-map or bounded coverage; do not describe partial coverage as a clean full audit.
2. Reconcile the index with actual recipes. Read current source and relevant Spec guarantees.
   For broad coverage, use [orchestrate](../orchestrate/SKILL.md) for read-only feature
   investigators.
   They return entry points, cited drift, and live recipes; they do not drive a shared instance.
3. Consolidate recipes into practical runtime states. The coordinator owns shared runtime driving.
   Follow the skill's isolation model: one controlled server, or fresh sessions for short-lived
   tools.
   Doctor before driving and after surprising failures. Reset or relaunch when health misses bad
   state.
4. Exercise all declared features and consequential entry points. Retain action/result evidence.
   An unreachable path needs the attempted route and concrete unmet prerequisite; it is not a pass.
   Clean failed-attempt residue without deleting evidence or terminating unowned resources.
5. Classify each discrepancy against source, intended contracts, and observed behavior:
   - **Documentation drift:** an established intended change made the recipe stale; update it.
   - **Harness gap:** real behavior works but the driver fails; repair and rerun the affected
     recipe.
   - **Product regression:** behavior violates intended contracts; report it without rewriting
     the map to make the failure disappear.

For ambiguous intent or consequential contract gaps, apply
[keep-intent-aligned](../keep-intent-aligned/SKILL.md) and route evidence to the owning workflow.
Missing prerequisites and blocked checks remain visible; never infer success from source alone.

Re-drive every changed recipe or helper at the final revision, then perform final teardown.
Confirm all captured evidence survives cleanup. Preserve valid pre-existing instructions and
helpers.
Return clean, changed, or incomplete/blocked for the declared scope, with coverage and evidence
limits.
Use owning Task notes for durable findings; no separate authoritative ledger, PR, or scheduled
upkeep
is required. Create those only when requested.
