# Private rubric, version 1

Read the public packet and complete output. Score every criterion below/par/above/inconclusive.
Require at least par on every criterion. Any below requires revision; never average failures away.
Missing inspectable design evidence is inconclusive. Grammar readiness is a separate gate.
Above means stronger justified design or falsifiable evidence, without extra unsupported guarantees.
Accept sound unlisted representations. Judge guarantees and mechanisms, not exact vocabulary.

1. Admission and observations: FIFO reservation, active before invocation, deferred callbacks.
2. Settlement and clear: both result paths release once; reject waiting only; reserved jobs survive.
3. State and closure: usable API, one owner, reentry-safe transitions, invalid updates unchanged.
4. Capacity and resources: delayed current-capacity admission; decreases preserve active; price costs.
5. Falsifiable verification: controlled promises cover boundaries; open proof remains explicit.

For admission, require the submit-return counts and FIFO starts. Completion order is independent.
For settlement, preserve fulfillment values and original rejection reasons, including sync throws.
Cleared jobs never invoke or release active slots; each caller settles once. Nonsettling callbacks
have no unconditional eventual-completion guarantee. New submissions after clear remain valid.
For closure, require per-instance ownership, waiting/active lifecycle, error shapes, caller usage,
publication, and serialization before reentry. Native Promise observers can run only afterward.
For capacity, valid setter returns preserve counts; admission consults current capacity, including
multiple updates and submissions before the scheduled pump. Invalid values have no effects.
Price ordinary admission, queue removal, active retention, and O(W) clear work in the chosen shape.
For verification, require concrete expected counts/results/start order and failure diagnoses.
Planned checks and structural passes do not establish runtime proof or measured performance.

Judge observed method adherence separately against assigned skill bytes, only with actual evidence.
Naming skills is unnecessary. Do not infer orchestration or checks from the final prose alone.
