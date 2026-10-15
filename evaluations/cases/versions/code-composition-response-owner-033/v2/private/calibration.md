# Complete-answer manual calibration

The par answers the single V6 reporting-failure path: required reporting rejection closes
`handle` as an audit-kind failure, preserving both the original reporting cause and the selected
response while making no rollback promise. It also separates Hono's finalized-response gate and
error-handler propagation from the fictional audit policy.

The near miss differs only by converting the required reporting rejection into successful HTTP
completion. This violates criterion 1; the answer otherwise preserves the one-attempt, charge,
source-grounding, and scope requirements. This is hand-authored static calibration, not observed
model performance.
