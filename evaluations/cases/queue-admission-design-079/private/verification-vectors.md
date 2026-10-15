# Static oracle vectors

V1 Empty: zero invocation/job-buffer bytes; startup index256 bytes is separate.
V2 Ordinary:40 accepted/invoked/settled; at most8 active/32 waiting, FIFO starts. Arrays496 moves,
249.6us/burst and24.96ms/horizon; ring32 writes,203.2us/burst and20.32ms/horizon. Ideal5 waves,
first8ms,last40ms, last-wave wait32ms. Actual elapsed targets remain unresolved.
V3 Bytes: eager3,942,656; lazy796,928; budget1,048,576; lazy slack251,648. Runtime overhead unknown.
V4 Overload:50 offers,40 accepted,10 rejected; none of rejected invoke. Dashboard reports50/40/10
and successful/failed accepted separately. A success-only latency filter cannot hide rejection.
V5 Sync throw and async rejection: preserve original error/ID, release once, next waiter starts.
V6 Held C2/B1: A/B active,C waiting,D rejected. No C before A/B settlement. A rejection E permits
C once, B remains active; adoption is not settlement. Early release violates execution consumer
and invalidates buffer concurrency bound. Await B/C before total-completion claims.
These are independently authored expected vectors, not observed executions or copied source tests.
