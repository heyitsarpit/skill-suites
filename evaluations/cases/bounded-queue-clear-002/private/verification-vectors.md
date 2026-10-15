# Public-obligation vectors

Each vector is planned static calibration, not an executed runtime check.
Use manually controlled native promises and a drainable microtask harness; avoid elapsed-time tests.

| Vector | Expected boundary |
|---|---|
| Capacity 1; submit A/B; before microtasks | active=1, waiting=1; no invocation |
| Clear before A invocation | returns 1; B QueueCleared; A still reserved and later invoked |
| Repeat clear | returns 0; no second settlement |
| Submit C after clear; A rejects | original A reason; C reserved once after release |
| A throws synchronously | same rejection reason; active released once; next job can start |
| A fulfills an object | caller receives the same object; no replacement value |
| Increase 1->3 then decrease 3->1 before pump | active=1, waiting=2; pump reserves none |
| Increase remains 3 | B then C reserved; active=3, waiting=0 before invocation |
| Decrease 3->1 with D waiting | releases leaving active=2 or 1 do not reserve D |
| Last excess completion leaves active=0 | D reserved; active=1, waiting=0 |
| Set 0, Infinity, fraction or negative | TypeError; counts/capacity/queue unchanged |
| Callback A reenters submit/clear | A remains active; nested waiting clear settles only waiting |
| Clear before capacity pump | cleared functions never run when the old pump fires |
| Two independent instances | reservations and clear outcomes never cross instances |
| Callback never settles | its reservation remains; no guaranteed caller settlement time |

Require tests to observe bookkeeping transitions explicitly. Arbitrary one-tick assertions can
observe caller promise settlement before a separate reaction completes; they are not sufficient.
