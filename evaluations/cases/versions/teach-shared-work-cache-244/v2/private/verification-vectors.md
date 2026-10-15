# Verification anchors

These static outputs bind to the public schedule and normal-return pseudocode.

| Stop | Expected work/return | Expected keyed table |
|---|---|---|
| S1 | A runs, held; no return | R1, not ready |
| S2 | A remains held; B waits; no return | R1, not ready |
| S3 | only A work ran; B and C return `preview-v1/nil` | R1, ready |
| S4 | A returns `preview-v1/nil` | empty |
| S5 | D returns `nil/origin offline`; E work runs, no return | R3, not ready |

B and C callbacks do not run in current code. D's R2 is deleted before E arrives. The Spec
counterfactual retires R1 before waking; C then starts its own load and returns `preview-v3/nil`.
W1 directly records duplicate-origin-work avoidance. History fragments do not state a
wake-before-delete motive. The public prompt does not require an expanded timeline or experiment.
