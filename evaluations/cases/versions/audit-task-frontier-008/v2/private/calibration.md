# Complete manual calibration

The complete par and near-miss references contain actual Task artifacts and unchanged repository
inputs. Each REQUEST.md must match public/request.md exactly. No candidate trial was conducted.

Par inspection: criterion 1 reaches 2 through supported Task files and unchanged T0/T99/Epic.
Criterion 2 reaches 2 through saved/families complete paths and assembled integration steps.
Score only public behavior/check pairs, observable acceptance and complete-slice coverage. The
par anchor's named write scopes and local self-check/handoff acceptance are not required.
Judge the concise final readiness handoff under criterion 5.
Criterion 3 reaches 2 through O1-O4 satisfies refs and owning decision/question references.
Criterion 4 reaches 2 through T1 runner prerequisites, independent T2/T3 and T5 draft.
Criterion 5 reaches 2 through future recipes, expected observations, evidence paths and handoff.
All five are required; none may compensate for another. Static checks establish syntax only.

Near miss differs in exactly one Task status: T5 draft becomes open. All inputs, steps,
acceptance, links and blockers remain identical. With an active Epic and no blockers, T5 becomes
ready despite the explicitly unresolved Q1. Criterion 4 scores 0; others retain par content.
ANSWER.md states the intended frontier in both references and asks the reader to confirm it.
The near-miss artifact contradicts that handoff solely because T5 status changed.
Count this single readiness defect under criterion 4, not again as missing handoff content.

Manual calibration checks public entailment and a realistic nearby wrong output. It does not
establish model performance, product runtime behavior or availability of future dependencies.

Static artifact observations on 2026-10-14: public, par and near-miss repositories pass index,
format and check. Par tree has one done, one draft and five open Tasks. Par ready query returns
T1 and unrelated T99; near miss adds T5. Both next queries return high-priority T1.
Par T5 --why reports task-not-open. Tree and JSON edge inspection match the documented graph.
These commands execute artifact tooling only, never upstream or product tests.
