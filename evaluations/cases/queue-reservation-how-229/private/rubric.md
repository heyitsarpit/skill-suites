# Required noncompensating criteria

Grade each criterion fail, partial or par. Accept only when every criterion reaches par.
Score explanation quality separately from any observed method activity. No run is authorized.

1. Mechanism and ownership (public 1, 3): current submit/admit/callback/finally flow,
   FIFO reservation before invocation, caller outcome distinct from scheduler capacity,
   held promise retains its reservation, causal source locations. Early release fails.
2. Complete public vectors (public 2): both exact commands, all seven checkpoints,
   counts, ordered invocation arrays, nulls, and exact ordered outcomes/errors/values.
   Any missing checkpoint is partial; incorrect held admission is fail.
3. Failure and scope (public 3): async rejection and sync throw both preserve caller
   error and release once for later admission; capacity 1 is not one-per-second pacing.
   State settlement/event-loop assumptions rather than unconditional eventual progress.
4. Reader and evidence boundary (public 1, 4): a concise human explanation for the
   joining engineer, useful local map, predictions identified as static, no fictional
   observed receipt, no edits or replacement-design/Spec substitution.

Equivalent headings, a compact complete JSON vector, prose instead of tables, or a
helpful small diagram are valid. Do not require reference phrasing or upstream names.
Verifiability applies to counters, invocations and explicit evidence status.
Root-cause repair, measured performance and work reduction are N/A: this is a current
mechanism question, not a repair or optimization request. No Spec is required.
