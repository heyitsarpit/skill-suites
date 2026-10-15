# Source and adaptation

G2: https://github.com/golang/groupcache
Commit: 2c02b8208cf8c02a3e358cb1d9b60950647543fc.
Source: evaluation-sources/groupcache/consistenthash/consistenthash.go, lines 28-80.
Add lines 53-61 appends replicas, overwrites collisions in input order, sorts once per call.
Get lines 65-80 uses first >=, wrap and empty. Original Add already permits batch inputs.
Independent source, Apache-2.0; full license and exact file attribution copied beside this note.
Public synthetic caller invokes Add per node; workload, profile, budget and samples are original
fictional assumptions. No source, workload, candidate, benchmark or model execution occurred.
Method: optimize-software/SKILL.md sections 1-5, formulation.md, algorithms.md, validation.md;
work-reduction/SKILL.md Discover reductions, Compose reductions, Price retained work.
Source identity/static arithmetic and packet hashes checked only. No skills/global edits or commits.
