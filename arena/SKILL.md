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

Spawn N parallel candidates for one task. Pick a base, graft the best ideas from the others, and
verify it.

## 1. Frame

1. Write one prompt naming the artifact, requirements, constraints, and shared source material.
2. Define 3–6 gradeable criteria. Keep the scoring rubric for the coordinator and judge; include
   every binding requirement in the candidate prompt.
3. Choose N candidates and their configured models within the run budget.
4. Assign separate paths. Use [orchestrate](../orchestrate/SKILL.md) for dispatch and isolation.

## 2. Fan out

Dispatch the N candidates within the orchestrator's concurrency limit.
Give each the same prompt, source material, and assigned output path.
Require an artifact, checks, and a short rationale naming rejected alternatives and assumptions.
Record dropouts. If fewer than two candidates finish, report that comparison could not be completed.
If delegation is unavailable, work serially and disclose the lack of independence.

## 3. Cross-judge

After candidates finish writing, spawn one read-only judge on the configured model. Give it the
rubric and every candidate. Require per-criterion scores and a reasoned base choice. Run the judge
alongside your reading. If unavailable, score yourself and report the limit.

## 4. Pick a base

Read every candidate end to end. Score each against every criterion. Compare your scores with the
judge's. Resolve disagreements against the artifacts and evidence. Pick the strongest base. Break
ties by which design a future maintainer can extend without breaking invariants. Prefer the cleaner
boundary or smaller API when otherwise comparable.

## 5. Graft

Read each other candidate again. Select the ideas worth porting, usually one or two per candidate.
Graft each selected idea into the base by hand. Keep one coherent design. Record each adopted idea's
source and why others were rejected. If candidates converge, retain the base when no improvement is
needed. If ambiguity caused incompatible designs, reframe and rerun.

Use [to-spec](../to-spec/SKILL.md) for consequential contract changes. Use
[keep-intent-aligned](../keep-intent-aligned/SKILL.md) when selection changes recorded intent.

## 6. Verify

Run the required checks on the combined artifact against the original requirements and rubric. If
checks fail, return to framing for wrong requirements, grafting for a missed idea, or repair for an
implementation defect. Rerun affected checks.

## Output

Return one combined artifact and one short synthesis note: rubric scores, base and reasons, judge's
recommendation, adopted ideas and sources, rejections, dropouts, checks, and remaining gaps. Keep
material decisions in the owning Task or Spec; link substantial reports in workflow/reference/.
