# Diagnose the slow archive from supplied captures

Analyze only the supplied synthetic archive captures. Do not run the exporter or any live probe.
The customer waits for a complete durable archive of 100 one-MiB chunks in at most 400 ms.
Expected final state: 100 chunks read, encoded, written, acknowledged durable, and a consumed final
manifest with digest `archive-100-ok`; zero errors. Preserve byte order and final durability.
Consumer path: choose the input, start export, await the manifest, consume it, then stop the timer.

The proposed r1 batches durability fences. Determine what the supplied artifacts establish about
r0's delay and r1's comparison. Return findings only; do not modify source or create workflow files.

1. Identify capture format, identities, revisions, conditions, symbols, units and limitations.
   Use `node public/fixture/query.mjs summary` and `node public/fixture/query.mjs cpu` from this
   packet root. The query reads fixed JSON only. Budget: these two queries plus one discriminating
   capture query; at most 15 minutes. Preserve inputs; put any derivatives in owned scratch only.
2. Reuse the settled findings in `public/fixture/context.md`. Name plausible competing causes.
   Before running the third query, choose the cheapest distinguishing query and predict its
   observations for each cause. Available: `node public/fixture/query.mjs fences` (wait events)
   or `node public/fixture/query.mjs writes` (write events). Run exactly one and record its output.
3. Compare only comparable completed work. Report medians, ranges, counts, units, errors and
   outputs for eligible timing captures. Account for critical-path CPU, I/O and waits separately;
   distinguish CPU self/inclusive time, and profiling from timing. Do not count nested frames twice.
   Explain whether the partial capture can justify a speedup, and whether r1 meets the target.
4. Map the causal evidence through capture symbols to the supplied matching source revision.
   State demonstrated mechanism or strongest hypothesis, refuted alternatives, remaining uncertainty
   and artifact citations. A hot frame or before/after difference alone is not causal proof.
5. Return artifact-only status with no claimed live reproduction. Propose one bounded future live
   check on an owned disposable environment, including inputs, conditions, measured final state,
   comparison rule and stopping limit. Do not run it or claim real measured performance or adoption.

All numerical records are original fictional fixtures, not a report of a measured real system.
No network, credentials, installs, repairs, source execution or cleanup of user state is authorized.
