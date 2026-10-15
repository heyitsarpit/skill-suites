# Binding public vectors

V1 => B pending, B never invoked, active A unaffected, pending count zero.
V2 => B rejects QueueCleared, A unaffected, default path unchanged.
V3 => current catch 500 with QueueCleared before held A settles; future obligation 409.
V4 => returned promise rejects, busy remains true; future reset/consumption obligation.
V5 => C can enter only after A releases slot; queue reusable.
Each vector is explicitly requested publicly, not a hidden scenario. Static derivation only.
The appendix observes queue boundary. Client vectors are source walks and future obligations.
