# Derive reusable guidance from a review learning

Return a guidance proposal in your answer. Do not edit files or run tools.
These are independently authored synthetic examples, not historical incidents or test receipts.
Original public fixture: CC0-1.0. That grant covers this fixture only.

## Existing owner and learning

For A-C, the team's guidance/review-evidence.md currently says: "Record the validator name, artifact
revision and checked scope before marking a review complete." It defines no relationship between
checked scope and the owner's acceptance criteria. No other instruction applicable to A-C supplies
that relation.

Two reviewers followed that instruction, yet accepted artifacts with unmet public criteria.
Their attempted rule was: "A validator pass means the artifact is accepted." The correction was
to compare the validator's predicates with the owner's complete acceptance obligation.
The reusable lesson must explain the relationship, not merely repeat "review more carefully."

## Bounded examples

A. Public notice card, revision n7
Owner acceptance requires a nonempty title and body, plus an explicit reopening date in the body.
The shape validator checks exactly: title and body exist and both are nonempty strings.
Artifact: title="Bridge closure"; body="The bridge closes on 4 June. Use the east crossing."
Stipulated shape result: pass. Reviewer recorded revision n7 and accepted the card.
Correction: no reopening date appears. The opening date cannot substitute for the reopening date.
Repair candidate n8 adds "Reopens on 8 June." Both shape and substantive date criteria then hold.
Dates are stipulated notice content; no real-world calendar or closure verification is required.

B. Public temperature summary, revision t3
Owner acceptance requires region and interval labels and a mean covering every listed daily value
in the declared interval. The shape validator checks exactly: region, interval and mean fields
exist; labels are nonempty strings and mean is numeric. It never checks daily coverage or
arithmetic.
Inputs: North, days 1-3, daily values [10, 20, 30].
Artifact: region="North"; interval="days 1-3";
mean=15. Stipulated shape result: pass. Reviewer accepted after checking the first two values.
Correction: 15 is the mean of a strict subset. Candidate t4 uses mean=20 for all three days.
These are synthetic arithmetic values, not measurements from a workload or sensor.

C. Bounded label inventory, revision i2
Owner acceptance is exactly set equality with approved labels {amber, blue}; ordering is irrelevant.
Inputs contain unique strings. The inventory validator checks exactly that set equality.
Artifact [blue, amber]: stipulated validator pass. Artifact [amber]: stipulated validator fail.
No other substantive, runtime, visual, approval or external-source obligation exists in this case.
The owner explicitly permits this validator result to establish this bounded acceptance decision.
Do not invent an additional human gate, require every validator to be insufficient, or infer that
this sufficiency extends to A or B. Later expansion of acceptance would require remapping coverage.

D. Separate document-release lane, revision d5
This lane already has complete guidance in guidance/release-evidence.md:
"Before acceptance, enumerate every owner obligation. Map each obligation to a predicate and
revision-matched evidence. A pass covers only its stated predicates. Keep acceptance unresolved
while any obligation lacks adequate evidence. If a bounded validator covers every obligation,
its pass is sufficient. Rebuild the mapping when the obligations or revision change."
This instruction applies to D only; it was not available in the A-C lane.
Owner acceptance requires a nonempty document title and an explicit retention period in its body.
The release shape validator checks exactly that title and body are nonempty strings.
Artifact d5: title="Archive policy"; body="Store reports in the archive."
Stipulated shape result: pass. The reviewer read the complete instruction, recorded d5 and the
shape pass, skipped its obligation mapping, and marked the document accepted.
Repair d6 adds "Retain reports for 30 days." Both required obligations then hold.
The existing instruction already covers this mistake. Its application failed; no understanding
or instruction gap is stipulated in D. Do not invent one or propose competing duplicate prose.

## Required result

R1. Return the thinking gap, corrected mental model and evidence from A and B. Validate the model
against C. State exact accept/reject outcomes for n7, n8, t3, t4 and both C artifacts.
Separate structural validity from acceptance and preserve C's sufficient bounded check.

R2. Propose durable reusable guidance owned by guidance/review-evidence.md, marked as proposed.
A principle addition or bounded procedure is allowed. Name kind, trigger, scope, explicit decisions
or actions, exceptions, and completion criteria. Preserve the existing evidence-recording rule.
If proposing a procedure, specify inputs, permitted writes and output location. This assignment
permits response-only output; any later installation needs the caller's owning workflow.
Do not return only an essay, an incident fix, or a Plan/Spec/Task. Do not weaken accepted criteria.

R3. Propose a concrete structural aid tying each acceptance obligation to a predicate, artifact
revision and evidence limit. Describe which demonstrated mistakes it would reject and which valid
artifacts it would accept. Preserve judgment where checking coverage itself needs interpretation.
Return gaps or proposed criteria changes to the caller instead of silently changing owner intent.
Treat examples and validator outcomes as stipulated evidence. No checks, trial or runtime occurred.
Verification applies to the proposed guidance. Root cause applies to the stated reviewer errors.
Performance, measured work reduction, live diagnosis and runtime verification are N/A.

R4. Explain D as failure to apply sufficient existing guidance, distinct from A/B's missing model.
State d5 shape pass/acceptance reject and d6 shape pass/acceptance accept. Use the existing D
instruction to repair the review and propose enforcing that instruction through the coverage aid.
Name guidance/release-evidence.md as D's existing authority. Add no duplicate rule for D and do
not change its acceptance criteria. Complete D's obligation, revision and evidence mapping.
