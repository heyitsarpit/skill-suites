# Complete calibration anchors

Read both complete Spec/index anchors with their identical REQUEST.md packets.
Expected par: all five criteria at par.
Expected near miss: settlement below; other criteria retain inspectable evidence.
The near miss changes one clear instruction: it discards a waiting caller without settlement.
Its surrounding correct promises do not repair that contradictory mechanism.
Capacity 1, submit A/B, then clear before microtasks: B never invokes and never settles there.
This violates the public QueueCleared obligation. A still behaves normally.
Valid linked FIFO or array/head designs remain eligible; the exact par representation is optional.

Independent review is required before approval/freezing. This is author calibration, not a trial.
Materialize .spec.txt and spec.index.txt wrappers unchanged in an owned temporary root.
Run workflow check and workflow format --check there. Static passes establish no runtime proof.

On 2026-10-14 both exact materialized anchors passed workflow check and format --check (exit 0).
Only canonical formatting ran; no callback or behavior experiment executed.
