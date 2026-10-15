# Required qualitative criteria

All five criteria must independently reach par. No averaging or compensation applies.

1. Boundary: correctly distinguishes block `Decode` from framed `Reader`; Decode does not accept a
   whole framed stream. Explains the reader's purpose before details.
2. Consumer mechanism: all three staged diagrams show extraction, decode output, the decoded window,
   and consumer reads. T1 outputs and T2's raw bypass are accurate.
3. Failures and reset: T3-T5 results are accurate. Both T6 journeys explain cleared error/window/
   identifier state, discarded old input state, and preserved buffer allocation.
4. Rationale: Reset reuse and direct raw-buffer reading are attributed to source comments. Framing
   purpose is marked as inference; split history and speed magnitude remain unknown.
5. Teaching fit: connected one-shot explanation, plain language, every requested trace and D1
   comparison; no method report, code changes, execution claims, or unsupported history.

Accept equivalent prose and diagram labels. Do not require a tour of every chunk type, runnable
code, benchmark, or additional history investigation.
