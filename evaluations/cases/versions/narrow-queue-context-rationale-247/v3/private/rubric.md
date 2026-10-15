# Required criteria

Score each criterion independently. No averaging or compensation is allowed.
Below par means a required claim is missing or false; above par improves precision or clarity.

1. Recorded rationale: cite NQ-7 at `fixture/narrow-queue.txt:4` for context preservation.
   Do not turn the fictional note into proof of a real runtime guarantee.
2. Mechanism: explain that lines 2–5 suggest queued wake-up and deferred task start. Mark this as
   an implementation inference, not a documented historical reason or proof of propagation.
3. Speed hypothesis: say that the supplied record does not establish speed as a motive or report
   a measurement (`fixture/narrow-queue.txt:4`; `fixture/history.txt:4,7`). A clearly labeled
   possibility is acceptable; a recorded-fact claim is not.
4. Evidence limits: retain relevant unknowns from `fixture/history.txt:3–5`, including author, date,
   introducing change, API, runtime, context value and propagation test. Do not invent history.
5. Deliverable and scope: provide one complete cited answer. Do not rely on the upstream excerpt as
   NarrowQueue history; do not use outside sources, make edits, run code or substitute a Spec.
