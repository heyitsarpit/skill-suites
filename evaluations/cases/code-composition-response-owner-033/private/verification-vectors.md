# Static vector bindings

V1 checks charge/audit count and closure. V2 distinguishes successful finalization gate.
V3 distinguishes error override and retained cause. V4 checks real repeated-next rejection.
V5 checks not-found gate and per-invocation state. V6 checks required reporting rejection,
accepted charge versus completion and no recursive reporting. V7 checks non-Error normalization.
All observations are supplied public expectations; no fixture/candidate has been executed.
Par covers each; near miss changes only V6 reporting-failure closure and fails dimensions 2/3/4.
