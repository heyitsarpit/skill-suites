# Static calibration vectors

V1 Source boundary: reserve before start; caller promise is published before completion; active
count falls and queued work resumes only after the result promise settles. Do not infer imported
queue storage or cost.

V2 Ordinary cost: the array makes 32 enqueue writes and 496 descriptor shifts, for 528 queue
operations. It costs 252.8 microseconds per burst and 25.28 ms per horizon. The ring writes 32
enqueued and 32 dequeued indices, for 64 writes; it costs 206.4 microseconds per burst and
20.64 ms per horizon. The modeled difference is 464 operations or 46.4 microseconds per burst,
and 4.64 ms per horizon. Scheduler CPU is not elapsed time.

V3 Storage: eager peak 3,942,656 bytes. Lazy peak 796,928 bytes against 1,048,576, leaving
251,648 bytes. Runtime and external/consumer memory remain outside the budget.

V4 Service and overload: five ideal ordinary waves; first/last service lower bounds 8/40 ms;
last-wave queue wait 32 ms. The overload offers 50, accepts at most 40 and rejects 10.

V5 Errors and held probe: preserve original IDs and errors; release once after settlement. With
C=2/B=1, A/B are active, C waits and D rejects. Rejecting A with E starts C once while B remains
active. No total drain claim before B/C settle.

These are independently derived static expectations, not observed behavior or copied source tests.
