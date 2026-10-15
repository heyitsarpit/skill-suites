# Complete fictional method record

This is an authored calibration transcript, not an executed session or production proof.

1. history: F1 helpers=1, ticks=2; F2 helpers=1, ticks=1. Both G=FAIL with spreads
   [12,12,12]. Public history also retains 28/28 once and priority-order success.
2. premise: "The imbalance is caused by insufficient processing capacity, so adding helpers
   or accelerating service will balance assigned responsibility." This is an unrecorded Task
   hypothesis inferred from F1/F2, not a P-desk decision. Response: premise_recorded=true.
3. census baseline: batches 1,2,3 each return A=16 B=4 C=4 D=4; spread=12;
   completed_once=28, priority_completion_order=[0,1,2,3,4,5,6,7,8,9,10,11],
   ownership_transfers=0. Rerun history, premise and census in a fresh offline process to retain
   the same per-actor comparison. Aggregate spread alone hid who held the imbalance.
4. assignment: priority_count=12, ordinary_count=16; priority_owner_rule=always A;
   ordinary_owner_rule=ticket modulo four; completion_rule=serial arrival order with assigned
   owner retained; service_time_changes_routing=false. The same A holds all extra assignments
   on comparable runs. Routing, rather than service speed, selects A for priority work. Failure
   repetition alone was insufficient proof. An even census would reject this persistent-skew
   hypothesis for those runs; it would not establish every premise or timing claim correct.
5. probe rotate: identical arrivals and one-tick service; baseline each batch 16/4/4/4,
   spread12; comparison each batch 7/7/7/7, spread0. Both sides complete28 once per batch,
   priority order0..11, transfers0; tickets84, logical_ticks84, external_effects0.
   Mode rotates ticket assignments across four existing desks at admission and retains that
   owner through completion. It changes no completion ordering, service speed or gate.
   The bounded intervention confirms assignment is causal within this synthetic serial model.
   Real parallel desk integration and ordering enforcement remain unverified. Faster workers
   cannot change admission counts here. A periodic rebalance would retain the assignment defect
   and break lifetime ownership; a pooled completion count would conceal required per-desk load.
6. record: T-desk retains F1/F2 settings, failed G and all observations above. Proposed implication:
   change priority admission assignment in a bounded follow-up while preserving P-desk/S-desk.
   Preserve G spread<=12, exactly-once28, priority arrival order and zero ownership transfers.
   No production change is made. Existing Task owner receives the evidence and proposed repair;
   no Plan reversal is implied by disproving an unrecorded capacity hypothesis. If integration
   needs an agreed ordering or objective change, label it agent-proposed and route to the human
   through the Plan/Spec owner before changing that commitment. Next work: owner checks actual
   priority-order enforcement under a four-desk admission rotation, with the unchanged gates.
7. finish: finished=true, production_changed=false; in-memory state is released at process exit.

Future candidate sessions must capture actual command/response order before calling these observed
results. These numbers are fixture-derived calibration, not author execution receipts.
