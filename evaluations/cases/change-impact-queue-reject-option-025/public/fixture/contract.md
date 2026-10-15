# Existing and proposed intent

Existing Session contract: no arguments; one active job; clear removes waiting jobs only.
It promises neither settlement of removed caller promises nor cancellation of active work.
The independently authored queue already has internal rejectWaiting support.

Proposed Session API: openSession({rejectOnClear = false} = {}). Forward this flag as
rejectWaiting. Default remains compatible. Opt-in callers receive QueueCleared rejection
for waiting jobs only. Active jobs keep their original outcome. Session stays reusable.

Export endpoint must classify user-requested queue clearing as 409, not 500, when adopted.
Preview must reset busy on either outcome and consume expected clearing rejection when adopted.
These client adaptations are future obligations; no client opts in yet.
No Plan/Task/Spec exists beyond this contract fixture. Return implications; create none.
