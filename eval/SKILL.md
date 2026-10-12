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

Run realistic tasks without revealing the intended answer or private rubric. Inspect actual
outcomes.
Return a recommendation supported by trial evidence, not candidate self-reports.

## 1. Frame

Name the variants, target behavior, representative tasks, model assignments, trial count, and
budget.
Apply [design-for-verification](../design-for-verification/SKILL.md) to success, failure, and
diagnostics.
Define 3–6 gradeable criteria and executable outcome checks before running candidates.
Keep binding task requirements in the request; hold scoring criteria and expected answers privately.
Choose comparable inputs and conditions across variants; record skill revisions and run identities.

## 2. Prepare blinded trials

Give each candidate an isolated workspace with the guidance and context an ordinary task requires.
Use ordinary project names and one natural user request. Do not reveal other candidates, variant
labels, suspected defects, evaluation framing, or the answer being sought.
Keep coordinator notes, rubrics, and answer keys outside candidate-accessible paths.
Check actual tool access; separate folders alone do not establish isolation.
If private material cannot be isolated, disclose the leak and limit any claim of blinded behavior.
Declare permitted writes, external actions, cleanup, and stopping conditions in each worker brief.
Use [orchestrate](../orchestrate/SKILL.md) for configured models, dispatch, and isolation.

## 3. Run and observe

Run the declared trials. Capture outputs, actions, actual checks, failures, and run conditions.
Keep failed, blocked, and missing trials in the results; never silently replace them with successes.
Inspect supported activity records or scoped transcripts when instruction-following is a criterion.
Do not search unrelated private chats or infer file reads from self-reports.
If independent trials or required activity evidence are unavailable, report the evaluation limit.

## 4. Judge independently

Give a read-only judge the private rubric and outputs under neutral labels.
Hide model and variant identity; redact metadata that reveals them without removing outcome
evidence.
Use a different configured model family when available; disclose independence and blinding limits.
For a comparison, judge all variants on the same criteria and scale.
Require per-criterion scores, evidence, and unresolved claims; votes alone do not establish
correctness.

Read every output end to end. Run the outcome checks yourself and inspect relevant action evidence.
Resolve disagreements against artifacts; distinguish product quality from instruction-following.
Use [explain-the-number](../explain-the-number/SKILL.md) for claimed trial differences.

## 5. Recommend and hand back

Return variants, rubric, trial counts and conditions, scores, failures, evidence, and limitations.
Recommend adopt, revise, retain the current version, or inconclusive; explain the deciding evidence.
No single successful trial establishes general efficacy. Do not promote or rewrite guidance
automatically.
Apply [keep-intent-aligned](../keep-intent-aligned/SKILL.md) to material findings and their owners.
Clean up only owned resources after preserving evidence; this procedure creates no competing ledger.
