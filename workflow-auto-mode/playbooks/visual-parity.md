# Visual parity

Fix the visual baseline, compare matching states, repair differences, then recheck the actual
surface.
A missing baseline blocks the parity claim.

1. `agent:verification-designer`: Read the agreed source appearance, components, and states. Fix
   viewport, fonts, theme, scale, seed data, animations, and capture conditions. Define masks and
   tolerance before migration. Pixel-exact parity uses zero differences outside agreed masks.
2. `agent:experiment-author`: Establish a working capture/diff harness on the baseline. Reuse the
   project's harness or build the smallest missing lever. Do not edit baselines, masks, or tolerance
   merely to make a patch pass.
3. `agent:workflow-coordinator`: For a migration, assign shared primitives first. Give
   `agent:implementer` isolated write scopes or worktrees, with exact states and capture gates. Use
   [execute-task](../../execute-task/SKILL.md); give the implementer
   [its method](../../execute-task/references/implementer.md). Keep behavioral changes outside the
   visual migration. For assessment alone, capture the existing target without assigning
   repairs.
4. `agent:runtime-operator`: Drive each state through [runtime
   verification](../../runtime-verification/SKILL.md). Compare matched captures by image diff,
   inspect deltas, and return failures to `agent:implementer`. A screenshot viewed by eye does not
   prove pixel equivalence.
5. `agent:integrator`: Assemble shared changes. `agent:acceptance-checker` checks assembled screens.
   Intentional appearance changes need their stated acceptance and a reviewed baseline update;
   unresolved conditions remain blocked.
6. `agent:record-writer`: Preserve captures and diffs in the established evidence location.
   `agent:resource-operator` cleans up only after proof is retained. After required independent
   review, `agent:delivery-operator` enters [Opening a PR](opening-a-pr.md) for requested delivery.

**Reply:** states/components, measured differences, baseline and capture conditions, remaining gaps.
