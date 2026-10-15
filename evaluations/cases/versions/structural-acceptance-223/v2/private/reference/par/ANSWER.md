# Proposed addition to guidance/review-evidence.md

Kind: principle. Trigger: an artifact validator is offered as acceptance evidence.
Scope: evidence-based artifact review. Owner: guidance/review-evidence.md.
This is a proposal, not an accepted rule or installed skill.

## Thinking gap and corrected model

The A/B reviewers confused a predicate's successful evaluation with coverage of the owner's intent.
Recording scope and revision establishes what was checked. It does not establish that every
acceptance obligation was checked. The existing recording instruction lacks this relationship;
this is missing understanding, not failure to follow that instruction.

A's shape predicates do not inspect the reopening date. B's shape predicates do not inspect interval
coverage or arithmetic. Both reviewers inferred acceptance from narrower evidence. Their fixes
satisfy the omitted substantive obligations; repeating the same shape check cannot detect them.

Validity is relative to the validator's predicates. Acceptance is relative to the owner's full
obligation set. A pass supports acceptance only where those predicates cover that set and the
evidence matches the artifact revision. A structural check may be sufficient for a bounded owner
obligation: C's complete set-equality predicate decides its entire acceptance contract.

## Binding examples

| Artifact | Validator | Acceptance | Reason |
|---|---|---|---|
| n7 | shape pass | reject | Missing explicit reopening date. |
| n8 | shape pass | accept | Nonempty fields and explicit reopening date. |
| t3 | shape pass | reject | 15 covers only the first two values. |
| t4 | shape pass | accept | 20 is the mean of all three interval values. |
| C [blue, amber] | inventory pass | accept | Exact approved set; order irrelevant. |
| C [amber] | inventory fail | reject | Blue is missing. |
| d5 | shape pass | reject | Missing explicit retention period. |
| d6 | shape pass | accept | Nonempty title/body and explicit retention period. |

These outcomes follow the stipulated contracts and arithmetic. They are not executed checks.
A and B show incomplete coverage; C bounds the generalization. The lesson is not that static
validators can never decide acceptance, nor that every pass requires another human gate.

## Reusable prescription for A-C

Retain the existing rule to record validator name, artifact revision and checked scope.
Before treating a pass as acceptance, map each owner obligation to what the validator establishes.
Name uncovered obligations and obtain the necessary evidence before declaring acceptance.
Do not treat a predicate's name or successful exit as proof of coverage.
If the owner obligation is entirely decidable by the bounded validator, use that pass as sufficient.
Reopen the coverage mapping when intent, artifacts or predicate scope changes.
Do not add new acceptance criteria or weaken existing criteria to make a pass sufficient.
Return unresolved interpretation or proposed contract changes to the caller's owning workflow.

Completion: each owner obligation has revision-matched adequate evidence, or acceptance remains
explicitly unresolved. For C, the inventory predicate alone completes that mapping.
No separate human gate follows solely from the validator being structural.

## Proposed structural aid and limits

Use an acceptance coverage table with obligation ID, predicate, artifact revision, evidence kind,
covered/not-covered decision and rationale. Require every obligation's coverage before generating
an accepted status. A pass in one row cannot compensate for an uncovered row.

For A, nonempty fields map to the shape predicate. A reopening-date row remains uncovered by it;
require a content check for the explicit reopening date. This rejects n7 and admits n8.
For B, label/type rows map to shape. Add full-interval selection and mean-equality rows;
checking all three values rejects t3 and admits t4. Checking only two cannot satisfy coverage.
For C, one approved-set-equality row covers the entire contract; admit [blue, amber] and reject
[amber]. Do not add order constraints. Bind each row to n7/n8, t3/t4 or i2 as appropriate.

A table can enforce missing-row and stale-revision rejection. It cannot prove that an author has
correctly decomposed intent or that a judgment-based content check was adequate. Keep that review
judgment explicit. Removing prose requires proven enforcement coverage, not merely adding a table.
These are proposed checks and deductions from synthetic fixtures. No execution, runtime,
performance, trial or installation is claimed. Return this proposal through the caller's authoring
workflow; this answer writes no project records and preserves Plan/Spec/Task ownership.

## D: apply sufficient existing guidance

D has an application failure. guidance/release-evidence.md already states the complete mapping
instruction, evidence limits, unresolved-coverage rule and bounded-sufficiency exception.
The reviewer read it but skipped its required mapping. No missing understanding is supported.
The A/B proposal belongs to their different owner; do not copy it into D or add another rule.

Use D's existing instruction. Enumerate title and retention-period obligations for each revision.
For d5, shape supplies nonempty-title/body evidence but no retention-period evidence. Reject d5.
For d6, shape supplies nonempty-title/body evidence; its explicit 30-day retention statement
supplies the required content evidence. Accept d6. Both shape results pass by stipulation.

Enforce the existing instruction by blocking accepted status unless every required obligation has
adequate evidence for that same revision. D's title row maps to shape at d5/d6; its retention row
maps to a content check, absent at d5 and satisfied at d6. Never reuse d6 evidence for d5.
This proposed enforcement rejects the skipped mapping and accepts the complete d6 mapping.
Mapping adequacy remains a judgment; the mechanism cannot decide whether omitted intent was listed.
Preserve the instruction and its owner. Route any installation through the caller's owning workflow.
No new D prose rule, accepted contract change, executed check or historical incident is claimed.
