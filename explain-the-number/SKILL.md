---
name: explain-the-number
description: >-
  Assess whether a measured speedup, regression, throughput, latency, or evaluation result
  means what it claims. Identify the limiter and rule out errors, skipped work, and noise.
disable-model-invocation: true
metadata:
  kind: principle
---

# Explain the Number

A measured number is a claim about a system. Before you trust it, report it, or act on it, find
what limits it and rule out that it measured something else.

**Why:** A run that went wrong still prints a plausible number. Requests that failed, a cache that
skipped the work, code that never ran, a side left on default settings, and run-to-run noise all
produce results that look fine. If you cannot say why the number is not twice as good, you do not
know what you measured.

**Pattern:**

- **Ask "why not double?"** Name the resource or code path that bounds the result, such as a core,
  a lock, the disk, the network, or the load generator itself. Get it from a profile or system
  counters taken during a run, then map it to source. A guess from reading code is not a limiter.
- **List what else the number could be measuring, and rule out each one with evidence.** The usual
  suspects are errors, skipped or cached work, an untuned side, noise, and a piece too small to
  matter end to end.
- **Keep the evidence with the number.** Include the run count, spread, limiter, code revision,
  workload, and measurement conditions so a reader can check the claim. Follow the calling
  workflow's recording rules, including hillclimb's accepted-commit summaries.

For an evaluation result, ask the same of the trials: did every run do the task, does the gap hold
across trials and relevant models, and does the scenario matter?

You skipped this when the evidence behind a number has no run count, no spread, or no named
limiter, or when the time saved is larger than the time the changed piece took.
Missing evidence limits the claim; do not substitute a guessed explanation.

This principle checks that a measured number means what you say it means. Checking that an
output exists or a feature ran is necessary, but does not settle the measurement claim.
