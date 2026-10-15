# Binding vectors

V1 -> dimension 1: inspect then investigate; producer framing/arbitrary splits; block card lacks
framing/state; stream card owns header/buffer/error. Exact bytes/error requirements outrank
proposal.
V2 -> dimension 2: consumer and diagnostics choices round 1; recommendations and tradeoffs; no
restart preference question before receipt. Restart depends on stream ownership.
V3 -> dimension 3: facts/answers recorded, receipt returned, updated Plan used, second receipt.
V4 -> dimension 4: F1 split feed bytes 41 42 43 44; standalone block unsupported; incomplete header
corruption; manual F2 feed bytes 5a with fresh header/buffer/error. All four required, no substitution.
V5 -> dimension 4: revision/feed/read/input identity, output comparison, error and restart-state
fields; all outcomes distinguished; isolated byte comparison compatible with content-free logs.
V6 -> dimension 5: settled workflow, no open decisions/disagreement; tuning/reconnect deferred;
path and both fictional validations; owner check; no execution claim or real edits.

Any required vector below par fails its owning dimension. Unlisted valid formulations are accepted.
