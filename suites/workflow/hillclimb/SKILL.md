---
name: hillclimb
description: >-
  Improve one agreed metric through repeated, measured attempts: build and validate a benchmark
  harness, try one change at a time, keep only what a checked comparison proves, and record every
  attempt. Use for sustained tuning toward a target (latency, throughput, a score, a pass rate),
  not a one-off fix.
metadata:
  kind: procedure
  applies:
    - policy-records
    - principle-fix-root-causes
    - principle-claim-only-what-you-checked
---

# Hillclimb

Hillclimbing is slow, careful progress toward one number. You build a harness you trust, try one
change at a time against it, keep a change only when a checked comparison says it helped, and
write down every attempt, including the ones that failed. The method details live in
[the experiment method](references/experiment.md); this page is the loop.

If you were assigned only one piece (building the harness, taking a measurement, or keeping the
ledger), follow just that part of the experiment method and return the result. Do not start the
loop or hand out work to others.

## Before you start

A hillclimb needs an owning Task and a bounded run contract before you build a harness or take a
measurement. If there is no Task, report that; do not invent one.

## Steps

1. **Agree the target.** Reproduce the workload, and propose the metric, target, invariants to
   preserve, sampling rule, baseline, and stopping condition from what is already agreed. Choices
   that belong to the user go back to them. A baseline measurement, if authorized, can inform the
   target, but settle the target before tuning, and the sampling rule before comparing candidates.

2. **Build a harness you can trust.** Whoever builds the harness also proves it is sensitive: that
   it would notice the kind of change you are hunting. A separate measurement checker vets it with
   `check-benchmark`, confirming the work really ran, the outputs are right, and the noise is
   understood. Freeze the harness only after it passes that check.

3. **Try one thing at a time.** Choose a hypothesis you can measure, using `performance` when you
   need candidate ideas. One attempt runs on an isolated copy of the current baseline. Never stack
   changes that have not been measured, because then nobody knows which one helped.

4. **Judge each attempt.** The checker runs the frozen comparisons and regression checks and returns
   keep, reject, or inconclusive, with the revision, conditions, evidence, and lint output. Only a
   valid keep advances the baseline. A rejected attempt keeps its patch and evidence, and only that
   attempt's changes are undone. Kept changes are committed only when the user has authorized
   commits. If the conditions change, measure a new checked baseline before comparing again.

5. **Record every attempt.** Write each attempt into the owning Task using the experiment method's
   ledger, including failures and inconclusive ones; the record must outlive the scratch samples.
   Keep going through ready attempts until you reach the target, a limit, or a gate that needs the
   user. Product and test failures go back to whoever made the attempt; harness failures go back to
   the harness's author. Recheck affected evidence before the next keep.

## Who does what

One agent may build attempts, run them, and keep the record, as long as you say so; the checking
must stay independent of the attempt it judges. If a finding changes a contract, return it through
`policy-records`. If attempts keep failing for the same reason, question that shared assumption
before trying again.

## What to return

The starting and final metric, the attempt counts by verdict, the current verdict, the revisions,
the ledger, and the gap that remains to the target.
