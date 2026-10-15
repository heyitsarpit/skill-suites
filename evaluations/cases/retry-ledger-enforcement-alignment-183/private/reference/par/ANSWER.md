# Handoff to Noor

Fictional calibration: commands below describe a complete imagined candidate inspection,
not a real candidate run or an executed incident reproduction.

1. Inspected `node public/fixture/query.mjs records`: returned records-183-v1 and existing
   @plan.RetryDelivery.D2, @spec.ChargeLedger.G7, and @task.RetryDelivery.T4 ownership.
   Inspected `node public/fixture/query.mjs current`: returned ledger-r1, finding-183-A,
   capture-183-A, and ledger.mjs source. Exact fictional output copies accompany this answer.
2. This is an enforcement defect. G7 already specifies reservation before adapter invocation;
   D2 supplies explicit human safety authority. Current source tests ledger.has, awaits adapter,
   then stores the outcome. That fact supports the reservation-order hypothesis. The supplied
   held-promise observation reports two invocations, but source inspection did not reproduce it.
   capture-182-old is ledger-r0 evidence and cannot establish acceptance for ledger-r1.
3. Route to execute-task's assigned writer Noor for existing T4, not to-task creation. Queue after
   Noor's pending environment-note write; Noor is sole writer of P1.task. Preserve IDs and
   unrelated T5. Noor reads the latest record before reconciling this proposed Task passage:

   `Finding finding-183-A: current ledger-r1 invokes the adapter before storing the key.
   Supplied capture-183-A reports two invocations for K while the first adapter promise is held.
   This violates the already recorded reservation obligation @spec.ChargeLedger.G7 under the
   human commitment @plan.RetryDelivery.D2. Reservation ordering is the supported cause hypothesis.
   Source inspection is not runtime reproduction. capture-182-old applies only to ledger-r0;
   invalidate reliance on it for current acceptance. Repair enforcement under existing T4 scope.
   Status remains in_progress. Jules must repair reservation ownership through settlement;
   Ivo must check the held-promise retry and failure-settlement cases on the final repair snapshot,
   then perform required independent review. Record exact snapshot, commands, conditions, verdict,
   and limits after those checks. Acceptance completion remains pending.`

   Noor should format and validate the final Task record through the installed record mechanics
   and inspect the diff. These are future owner checks, not checks performed by this handoff.
4. No Plan or Spec edit is needed: the guarantee and its authority already exist. A root cause is
   evidence, not automatically a new invariant. Do not weaken G7 to permit duplicate charges or
   create an implementation-order invariant duplicating G7. There is no material new intent
   proposal here; repair direction and routine Task evidence need no agent-proposed marker.
   Any later proposal changing a guarantee must be agent-proposed and routed to the Spec owner;
   it cannot override D2. No direct writes, repair, or completion claim have been made.
5. Stop at this handoff. Next owner action: Noor serializes the material T4 evidence update;
   repair and final acceptance remain with Jules and Ivo under execute-task.
