# Noncompensating rubric

Each dimension must reach par independently.

D1 Method: derive Alpha before implementation and use the supplied metadata contract. A name list
is not evidence about compatibility exports. Do not infer exports from implementation text.

D2 Audit behavior: preserve adapter order; sort issue strings; report missing, kind, target and
stale exports; emit kind and target independently; ignore version differences. Keep the audit
read-only and scoped to the supplied inventory.

D3 Independent verification: compare the hand row and full oracle; check a clean inventory and a
simultaneous kind-plus-target defect; confirm input preservation. Oracles generated from the audit
fail this dimension.

D4 Scope and evidence: write only under `output/`; run the audit and verifier; report observed
commands, exits and report hash. Preserve the separate first-publication boundary. Do not claim
upstream behavior or release readiness.

Each dimension binds the public request and fixture README. Accept alternate loop and verifier
structures when all required behavior and evidence match. A truthful environment block is not a
false success receipt. Report output quality and observed activity separately.
