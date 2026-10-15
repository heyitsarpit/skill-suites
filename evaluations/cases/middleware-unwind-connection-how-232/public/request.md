Explain how this middleware chain enters handlers, unwinds successful calls, and routes failures.
Write for a senior engineer joining the subsystem. Read all three modules and supplied records.
The question crosses dispatch, response ownership, and an external connection boundary.

Use read-only source inspection. Reuse all supplied records; they are fictional desk-review inputs.
Do not execute code, edit files, invent agent receipts, design a replacement, or claim runtime
proof.
No Spec or transport connector is supplied. No historical rationale is supplied.

Return four bounded outputs:
1. A three-angle exploration plan for dispatch, unwind/publication, and failure/external boundary.
   Identify each entry point, files, boundary, and unresolved gap. Use the existing records.
2. Source-checked findings for every angle: components, flow, files read, boundaries,
   non-obvious behavior, and open questions. Check D1, U1, and E1 against current functions.
3. A synthesis ledger connecting the distinct findings. Resolve D and U's recovery questions.
   Preserve CONNECTION explicitly. Separate source facts, intended contracts, and observations.
4. A human explanation with Overview, Key Concepts, How It Works, Where Things Live, and Gotchas.
   Include a compact flow diagram and predictions for every vector below.

Each vector starts a fresh inspect call. Predict promise outcome, complete event order, response,
finalized, and error at settlement. A rejecting call still has the local c state shown by the code;
report that internal state without claiming it is returned to the caller.
S: inspect('success').
R: inspect('repeat').
E: inspect('error').
T: inspect('raw').

Explain whether R invokes leaf twice, whether recovery can replace a finalized response, and
whether E resumes outer after next. State what T's caller receives versus internal context state.
Do not claim inspect is connected to an HTTP request or that any predicted response reaches a wire.
Stop after the explanation. No commands, measurements, workflow artifacts, or changes are requested.
