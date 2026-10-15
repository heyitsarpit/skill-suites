# Binding static vectors

Source: public/fixture/context.md schedule, share.logic, PreviewSharing S8 and findings H1-W3.

| Stop | Work invoked | Returns by that stop | Table |
|---|---|---|---|
| S1 | A only, held | none | asset:7 -> R1, not ready |
| S2 | A only | none; B waiting | R1, not ready |
| S3 | A only | B and C: preview-v1/nil | R1, ready |
| S4 | A only | A also: preview-v1/nil | empty |
| S5 D finish | D | D: nil/origin offline | empty |
| S5 E entered | E runs | E has not returned | asset:7 -> R3, not ready |

B and C callbacks never run in current code. Spec counterfactual: C runs and returns preview-v3/nil.
Diagram edges must correspond to those paths. No timeline beyond E admission is required.
Different keys are independent; work runs outside the table lock; ready gate publishes both fields.
W1 direct origin-work suppression; W2 appears consistent, inferred; W3 unknown completion motive.
No completed success/error persists after deletion. C's short reuse window is not durable caching.
These derived vectors are static inspection, not executions or benchmarks.
