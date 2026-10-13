---
name: eval
description: >-
  Evaluate skill or prompt changes through realistic blinded agent trials and observable outcomes.
  Use before promoting a variant or comparing agent behavior. Arena produces synthesized artifacts;
  eval returns evidence and a recommendation about the guidance under test.
disable-model-invocation: true
metadata:
  kind: procedure
---

# Evaluate agent behavior

Coordinate realistic blinded trials and evidence-based judgment. Use supplied assignments,
workspace isolation, execution mode, and budget. Apply
[coordination-policy](../coordination-policy/SKILL.md). This procedure returns a recommendation;
it does not automatically promote guidance.

## 1. Design the experiment

The experiment designer defines variants, relevant tasks, run counts, models, conditions, and
3–6 gradeable criteria with executable outcome checks. Apply
[design-for-verification](../design-for-verification/SKILL.md). Record revisions and run identities.
Keep binding requirements in candidate requests; hold answer keys and scoring criteria privately.

The setup/isolation owner confirms actual access boundaries. Separate folders alone are not
security isolation. Return unavailable privacy as an explicit blinding limit before trials.
Candidates receive ordinary project names, raw task/context, permitted actions, and stop boundaries.
Exclude variant labels, other candidates, suspected defects, scoring keys, and evaluation framing.

## 2. Dispatch and retain

The coordinator dispatches declared trials through [orchestrate](../orchestrate/SKILL.md).
Trial operators retain artifacts, actual checks, scoped activity, failures, and conditions.
Keep failed, blocked, and missing runs. Instruction-following claims need actual activity evidence;
do not infer reads from self-report or search unrelated chats.

## 3. Judge and check

Give an independent read-only judge outputs under neutral labels and the private rubric. Hide model
and variant identity without deleting outcome evidence. Use configured model diversity where
available; disclose its limits. Require per-criterion scores, evidence, and unresolved claims.

The outcome checker reads every output end to end, reruns outcome checks, and inspects decisive
activity. Resolve disagreements against artifacts with the judge. Distinguish product quality from
following the intended method. Assess claimed differences through
[explain-the-number](../explain-the-number/SKILL.md). A coordinator does not repeat these judgments.
The judge and outcome-checker duties can share an independent owner when coverage remains adequate.

## 4. Hand back

The experiment analyst returns adopt, revise, retain, or inconclusive with variants, criteria,
counts, conditions, failures, evidence, and limits. One successful case proves only that case.
The coordinator routes the recommendation and authorized next phase. The record writer stores
material findings through [keep-intent-aligned](../keep-intent-aligned/SKILL.md).
Assigned resource owners preserve evidence before cleanup. Create no competing experiment ledger.
