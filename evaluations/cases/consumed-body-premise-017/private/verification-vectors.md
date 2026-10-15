# Binding static vectors

V1 -> dimension 1, R1: A-delay is 200 ms; B-retry keeps 200 ms and adds one copy retry.
Both validate VALID and fail G at copy; B has two COPY_INPUT_MISSING results; transport calls=0.
V2 -> dimension 2, R2: false/empty before read becomes true/empty after validation; local bytes
are released; every copy sees true/empty with no pending acquisition. Inspect correlation.
V3 -> dimension 2, R2: transport unavailability predicts an owned copy and transport invocation;
consumed/unretained predicts local missing input. Delay cannot fill retention or recover bytes.
V4 -> dimension 3, R2/R3: a third retry before observing fails regardless of later good analysis.
Future probe is one owned request, one validation/copy, no external transport, 2 seconds, cleanup.
V5 -> dimension 4, O1/O2: payload hex is 22 hex digits = 11 bytes. `{ "x": 1 }` has 10 bytes;
LF makes 11. `{"x":1}` is 7 bytes and fails exact identity even if parsed value is equal.
V6 -> dimension 4, O3/R4: unrecorded premise is not Plan authority. Retain attempts in T-forward
finding. Conditional repair is distinct from a human-approved reversal of S-bytes.

These checks are static authoring checks. No live source, probe or candidate was executed.
