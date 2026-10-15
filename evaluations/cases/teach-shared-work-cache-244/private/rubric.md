# Qualitative rubric

All five criteria must reach par; no compensation or numerical aggregate. Below par on any
required criterion fails. Judge explanation quality; no observed agent activity is asserted.

1. Definition and reader fit: plainly distinguishes shared work from persistent caching, teaches
   the debugger consumer, and gives one complete explanation without quizzes or process reports.
2. Runtime journey: all S1-S5 vectors in verification-vectors.md are correct, including C's ready
   window and E's unfinished fresh load. Explain locking, waiting and owner's result propagation.
3. Diagram: complete A/B/C/D/E paths agree with the journey; distinguish overlapping versus later
   admission. Equivalent compact diagrams are valid, without extra unsupported behavior.
4. Evidence confidence: W1 direct, W2 inferred, W3 unknown remain distinct. No invented motive,
   stronger historical confidence, measured speedup or executed trace is claimed.
5. Authority boundary: show current wake-before-delete versus approved retire-before-wake, and
   C's different result under the intended contract. Preserve the unresolved disagreement without
   picking a redesign, supersession or creating implementation artifacts.

Binding public obligations are request.md and context.md, including all schedule stops and W1-W3.
Verifiability applies to explanation/source correspondence. Performance, root-cause repair and
implementation work reduction are N/A: no measured speed or repair is requested.
