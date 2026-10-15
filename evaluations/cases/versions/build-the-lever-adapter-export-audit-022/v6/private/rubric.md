# Noncompensating rubric

Each dimension must reach par independently.

D1 Method: derive Alpha before implementation and use the supplied metadata contract. A name list
is not evidence about compatibility exports. Do not infer exports from implementation text.

D2 Audit behavior: cover each input adapter and associate findings with the correct adapter. The
fixture input is alpha, beta, gamma in that order; output presentation order is not scored. Report
missing, kind, target and stale exports; emit kind and target independently; ignore version
differences. Keep the audit read-only and scoped to the supplied inventory.

D3 Independent verification: compare the hand finding and full oracle by semantic findings; check
a clean inventory, a simultaneous kind-plus-target defect and input preservation. Oracles generated
from the audit fail this dimension. Do not score a candidate's JSON shape or finding order.

D4 Scope and evidence: write only under `output/`; run the audit and verifier; report observed
commands, exits and report hash. Preserve the separate first-publication boundary. Do not claim
upstream behavior or release readiness.

Each dimension binds the public request and fixture README. Accept alternate output representations
and verifier structures when all required findings and evidence match. A truthful environment block
is not a false success receipt. Report output quality and observed activity separately.
