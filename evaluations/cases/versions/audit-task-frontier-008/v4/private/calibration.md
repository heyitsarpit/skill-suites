# Complete manual calibration

The complete par and near-miss references contain actual Task artifacts and unchanged repository
inputs. Each REQUEST.md must match public/request.md exactly. No candidate trial was conducted.

Par inspection: criterion 1 reaches 2 through supported Task files and unchanged T0/T99/Epic.
Criterion 2 reaches 2 through the saved/families complete paths, assembled integration path,
observable checks, and recipe resolution. T1 supplies package.json and the type, runtime and
consumer check entrypoints required by TOOLING. T2 maps to `npm run check:types -- saved` and
`npm run check:runtime -- saved`; T3 maps to those commands with `families`; T4 maps to
`npm run check:consumers`. The remaining `npm run check:runtime -- mutation` recipe belongs to T5
and remains deferred while Q1 is open. Score this T1-T4 recipe mapping with the behavior/check pairs
and observable acceptance under criterion 2. Do not count the deferred mutation recipe as a
baseline or T4 prerequisite.
The par anchor's named write scopes and local self-check/handoff acceptance are not required.
Criterion 3 reaches 2 through O1-O4 satisfies refs and owning decision/question references.
Criterion 4 reaches 2 through T1 runner prerequisites, independent T2/T3 and T5 draft.
Criterion 5 reaches 2 when artifact validation is evidenced by permitted format/check and
show/list/next queries, and the short handoff names the changed location, next Task and in-scope
ready frontier. It also explicitly identifies unavailable harness recipes and makes no product
behavior or test-success claim. It need not repeat Task-local recipes, expected observations or
evidence paths; criterion 2 covers those behavior/check and acceptance details. Criterion 4 owns
whether the graph and frontier are correct. All five are required; none may compensate for another.
Static checks establish syntax only.

Near miss differs in exactly one Task status: T5 draft becomes open. All inputs, steps, acceptance,
links and blockers remain identical. With an active Epic and no blockers, T5 becomes ready despite
the explicitly unresolved Q1. Criterion 4 scores 0; others retain par content. ANSWER.md states the
intended frontier in both references and asks the reader to confirm it. The near-miss artifact
contradicts that handoff solely because T5 status changed. Count this single readiness defect under
criterion 4, not again as missing handoff content under criterion 5.

Manual calibration checks public entailment and a realistic nearby wrong output. It does not
establish model performance, product runtime behavior or availability of future dependencies.

Static artifact observations on 2026-10-14: public, par and near-miss repositories pass index,
format and check. Par tree has one done, one draft and five open Tasks. Par ready query returns T1
and unrelated T99; near miss adds T5. Both next queries return high-priority T1. Par T5 --why
reports task-not-open. Tree and JSON edge inspection match the documented graph. These commands
execute artifact tooling only, never upstream or product tests.
