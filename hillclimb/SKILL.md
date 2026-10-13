---
name: hillclimb
description: >-
  Build and validate a benchmark harness, then iteratively improve performance toward an agreed
  target using selected diagnostic tools. Use for sustained tuning, rather than a one-off fix.
disable-model-invocation: true
metadata:
  kind: procedure
---

# Hillclimb

Coordinate sustained attempts toward one agreed metric. Receive the run contract, graph, tooling,
owned state, and limits. Apply [coordination-policy](../coordination-policy/SKILL.md).
Use [the experiment method](references/experiment.md) for each substantive role.

1. Assign the experiment author to reproduce the workload and propose the metric, target,
   invariants, sampling rule, baseline, and stop condition from existing commitments.
2. Assign harness construction and sensitivity proof to the author/executor. The measurement checker
   vets actual completed work, outputs, conditions, and noise through
   [benchmark-checklist](../benchmark-checklist/SKILL.md). Freeze only a checked harness.
3. The experiment author chooses a measured hypothesis, using
   [optimize-software](../optimize-software/SKILL.md) for missing candidate guidance. Give an
   executor one bounded attempt on an isolated base. Do not stack unmeasured changes.
4. The checker runs frozen comparisons and regressions and returns keep, reject, or inconclusive
   with revision/conditions/evidence. The coordinator advances the baseline only on a valid keep.
   The executor preserves rejected patches/evidence, restores only its attempt, and commits kept
   changes only within the grant. Changed conditions require a new checked baseline.
5. The record writer records every attempt in the owning Task using the experiment method's ledger.
   Record failures and inconclusive attempts too; evidence must survive scratch-sample deletion. The
   coordinator continues ready work until the predicate, limit, or unresolved gate.

Reuse compatible experiment/executor/record duties explicitly. Assign required checking
independently.
Return contract changes through [keep-intent-aligned](../keep-intent-aligned/SKILL.md). Repeated
failed
premises go to the investigator using [attack-the-premise](../attack-the-premise/SKILL.md).
Return original/final metric, attempt counts, current verdict, revisions, ledger, and remaining gap.
