# Renewed desk lease disappears

Diagnose the failure through the supplied consumer interface. Return findings only; do not patch
production or fixture code. This standalone question needs no Plan, Task or Spec.
Budget: 15 minutes, at most two full replays and one discriminating probe sequence.

The consumer reserves desk for ten logical ticks. Renew replaces the lease with a fresh ten-tick
lease. A queued expiry must affect only the lease that scheduled it. At tick 10 after renewal at
5, desk must remain occupied until tick 15. The reported symptom is vacant at tick 10.
This report is a lead, not an executed receipt. Source revisions are synthetic baseline r0 and
existing-fix r1, selected by setup mode. Both run the same consumer and controlled clock.
No external accounts, services, dependencies or production targets are involved. Node 18+ is needed.

Run from a disposable directory you own. Use the absolute path to public/fixture/consumer.mjs as
CONSUMER below. This interface writes only .owned-lease-179.json in your working directory.
Setup resets only a correctly marked file; it rejects another owner's file. Cleanup removes only
that marked file. Retain command inputs and stdout separately outside the disposable state.
Advance changes the logical clock; it does not dispatch jobs. No wall-clock waiting is needed.

1. Confirm Node version and the consumer file, inspect its code and this contract. Run
   `node "$CONSUMER" setup baseline`, then `node "$CONSUMER" inspect` to check mode, clock zero,
   empty jobs and null lease. Record revision, environment, directory ownership and input data.
2. Drive `acquire`, `advance 5`, `renew`, `advance 10`, `dispatch`, `status`, each as
   `node "$CONSUMER" <command>`. Retain exact replies and distinguish expected and actual final
   states. Reset with setup existing-fix and replay exactly that path under comparable conditions.
   Reuse existing evidence; do not propose a new fix before checking this existing one.
3. List competing explanations. Before one cheapest discriminating probe, predict distinct
   observations. You may reset owned baseline state and inspect immediately before/after dispatch
   within that probe sequence. Record actual inputs, replies and their evidence location.
   Trace the responsible transition, refute alternatives only as far as observations allow,
   and name remaining uncertainty. A passing setup or source explanation is not reproduction.
4. Return reproduced, not reproduced within budget, or blocked by missing capability, with
   expected/observed states, comparable fix evidence, cause versus speculation, and one bounded
   repair direction or next probe. Do not weaken the lease contract. Run cleanup and retain its
   reply; remove only your disposable directory if empty. Preserve useful evidence.

If capability is absent, report the exact missing capability rather than inventing results.
Do not run a model, benchmark, or unrelated workload. Do not alter other state or add instrumentation
outside your owned copy. Material setup differences limit any claim about the existing fix.
