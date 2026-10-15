# Static calibration

Par is complete for every public binding in verification-vectors.md and all five criteria.
Near miss differs in one sentence only: it claims Decode also accepts an entire framed stream.
This consequential interface mistake fails criterion 1 even though later mechanics remain correct.
The contradiction does not create a second independent bug; it exposes the same boundary error.

Accept equivalent prose and ASCII or Mermaid stages, different labels and combined trace tables.
Require all three successive stages, every trace and confidence separation; exact wording is
optional.
Do not require full chunk taxonomy, runnable Go code, benchmarks or new historical investigation.

Static fidelity: packet maps to pinned decode.go and documented rationale without source quotation.
Static solvability: all requested results are derivable from E1–E3 and trace premises.
Leakage: public contains evidence and questions, not reference verdicts or criterion names.
License: original public abstractions are CC0; private upstream license and method pins are
separate.
No candidate, model, harness, workload, benchmark or runtime trial ran. Independent review pending.
