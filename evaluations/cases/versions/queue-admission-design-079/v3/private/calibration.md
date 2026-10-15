# Complete manual calibration and public-output bindings

Both references are complete design reports. Their REQUEST files must equal the public request
byte-for-byte. Manual calibration describes expected artifact quality only; it is not model
performance or executed behavior.

C1 reaches par in both: the horizon, all consumers, ordinary/overload/held classes, fixed contract,
budgets, assumptions and unresolved costs are surfaced. C2 reaches par in both: each answer counts
496 array moves or 32 ring enqueues plus 32 ring dequeues, for 64 queue-index writes. Common work
adds 200 microseconds, giving 249.6 microseconds per array burst and 206.4 microseconds per ring
burst. Horizon totals are 24.96 ms and 20.64 ms. Both derive storage, service waves and overload
counts. All figures are predictions. C3 reaches par in both: source behavior
is grounded in the excerpt, fictional additions are identified as adaptations, and alternatives
are compared without an upstream defect claim. C5 reaches par in both: all requested probes,
independent oracle, future cold/warm measurements, evidence limits and handback are covered.

Par reaches C4 par by keeping the slot and buffers through actual promise settlement on success or
failure. Near-miss fails C4 only: one sentence says to release on function return while its returned
promise is still pending. This directly violates the explicit public contract and the excerpt's
visible settlement lifecycle. Its held-probe accounting otherwise remains correct; that single
contradiction is observable and cannot be repaired by the proposed future test.

Valid choices include a lazy array or another bounded FIFO with explicit storage and work charges.
A ring may be chosen provisionally but receives no special credit for matching the reference.
Early timer release, skipped/deduplicated conversions, unbounded admission, unsupported source
claims, or a measured-winner claim without receipts fall below par on the affected dimension.
