---
name: reimagine-speed
description: >-
  Measure current performance, research credible comparisons, and propose ambitious targets.
metadata:
  kind: procedure
---

# Reimagine Speed

Before you pick an optimization target, find out how fast or cheap the system could really be.
Incremental targets come from looking only at your own numbers; ambitious ones come from knowing
what the best comparable systems achieve. This skill measures where you are, researches where
others are, and proposes a stretch target for the user to choose.

## Steps

1. **Name what you are measuring.** The operation, the workload, the environment, the guarantees
   that must be kept, and how much time you have for the investigation.

2. **Measure the current system.** Benchmark it with `check-benchmark`, reusing measurements that
   are still valid. If you cannot run it, say the baseline is missing rather than guessing one.

3. **Research what others achieve.** Find good measurements from comparable systems and cite the
   original sources with their conditions. Explain how hardware, workload, and guarantees differ
   from yours, and throw out comparisons that would mislead.

4. **Propose a stretch target.** Aim beyond an incremental improvement. Keep three things apart:
   what you measured, what comparable systems show, and what you only believe is feasible. Name the
   cheapest experiment that could test whether the target is reachable.

## What to return

The baseline, the references, the proposed target, the tradeoffs, and the cost of the experiment
that would test it. Recommend a target for the user to choose; never replace an agreed target or
start optimizing.
