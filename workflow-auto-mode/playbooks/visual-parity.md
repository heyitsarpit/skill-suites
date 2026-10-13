# Visual parity

**Coordinate this workflow through the role assignments below.**
A missing baseline blocks the parity claim.

1. Visual designer: Read the agreed source appearance, components, and states. Fix viewport, fonts,
   theme, scale, seed data, animations, and capture conditions. Define masks and tolerance before
   migration. Pixel-exact parity uses zero differences outside agreed masks.
2. Harness author: Establish a working capture/diff harness on the baseline. Reuse the project's
   harness or build the smallest missing lever. Do not edit baselines, masks, or tolerance merely to
   make a patch pass.
3. Coordinator: For a migration, resolve shared primitives first. Give component owners isolated
   write scopes or worktrees, with exact states and capture gates. Use
   [execute-task](../../execute-task/SKILL.md) for implementation; do not add behavioral changes
   under a visual migration. For assessment alone, capture the existing target without assigning
   repairs.
4. Visual checker: Drive each state through [runtime
   verification](../../runtime-verification/SKILL.md). Compare matched captures by image diff,
   inspect deltas, and return failures to the component owner. A screenshot viewed by eye does not
   prove pixel equivalence.
5. Integration owner/checker: Recheck assembled screens after integrating shared changes.
   Intentional appearance changes need their stated acceptance and a reviewed baseline update;
   unresolved conditions remain blocked.
6. Record/delivery owner: Preserve captures and diffs under workflow/reference/ or the existing
   evidence location. Remove owned runtime resources only after retaining the proof. Obtain required
   independent review, then enter [Opening a PR](opening-a-pr.md) for requested delivery.

**Reply:** states/components, measured differences, baseline and capture conditions, remaining gaps.
