# Queue acceptance Q1
Every removed waiting enqueue promise rejects with the supplied clear reason.
An omitted reason produces Error("queue cleared"). An active job continues normally.
clear returns before callbacks settle; no synchronous promise-observer ordering is promised.
collect is the production consumer. Existing exports must remain compatible.
