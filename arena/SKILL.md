---
name: arena
description: >-
  Spawn parallel candidates for the same task, pick a base, incorporate the strongest ideas,
  and verify the combined result. Use when the user requests candidate comparison or one attempt
  risks committing to the wrong design.
disable-model-invocation: true
metadata:
  kind: procedure
---

# Arena

Coordinate N independent candidates, a judge, an integrator, and final checking.
Use supplied scope, assignments, execution mode, and budget. Apply
[coordination-policy](../coordination-policy/SKILL.md). Keep binding requirements in every brief.

## 1. Frame and dispatch

The task designer defines one prompt and 3–6 gradeable criteria from the agreed requirements.
Keep the rubric with the judge/integrator; candidates receive all binding requirements.
The coordinator assigns separate outputs and configured models through
[orchestrate](../orchestrate/SKILL.md).
Candidates return artifacts, checks, assumptions, and rejected alternatives. Retain failed/missing
attempts. Fewer than two completed candidates means no completed comparison.

## 2. Judge

Give one read-only judge the rubric and every candidate. The judge reads each candidate end to end,
scores every criterion, and recommends a base with evidence. Prefer cleaner boundaries or a smaller
API when otherwise comparable. Use maintainability and invariant preservation to resolve ties.
The coordinator routes missing evidence or disputes back to the judge; it does not score artifacts.

## 3. Integrate

Give the assigned integrator all candidates and the judge's findings. Read every candidate end to
end. Score each candidate against every criterion independently of the judge. Compare scores and
resolve disagreements against artifacts and evidence before selecting the base. Select ideas worth
porting, usually one or two per other candidate, and graft them into that base. Read each source
again before porting; keep one coherent design.
Record sources, adopted ideas, and rejections. Preserve the base when candidates offer no better
idea. Return incompatible requirements to framing; disagreements about a base go to the judge.
Consequential contracts use [to-spec](../to-spec/SKILL.md) through the assigned design owner.

## 4. Check and return

The checker runs required checks on the combined artifact against the original brief and rubric.
Return PASS, ISSUES, or BLOCKED with revision, conditions, and evidence. Route wrong requirements
upstream, missed ideas to integration, and defects to their author. Recheck affected gates.
The coordinator advances only on a current verdict. The record writer stores material selection
and proof in the owning Task/Spec, applying [keep-intent-aligned](../keep-intent-aligned/SKILL.md).
Return combined artifact, judge scores, base rationale, graft sources, rejections, dropouts, and
proof.
