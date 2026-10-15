# The question

Why does NarrowQueue park a wake-up callback rather than the task, and is speed the reason?

# Recorded rationale

[Direct] The note gives context preservation as the reason: “Retain the submitter's async context
when the parked task later starts.” Source: fixture/narrow-queue.txt:4 (NQ-7).
This is the fictional record's explanation; it does not prove a real runtime guarantee.

# Implementation inference

[Inferred] Lines 2–5 suggest a separation between admission and task start: the backlog stores a
wake-up, and a promise continuation starts the task. That structure is consistent with the note.
Source: fixture/narrow-queue.txt:2–5. The structure alone does not establish historical intent.
[Speculative] Speed is a possible additional motive, but the record does not say that.
Source limit: fixture/history.txt, paragraphs 2–4. No benchmark or speed rationale is supplied.

# Gaps and confidence

The recorded context rationale is direct. The admission/start explanation is an inference.
We cannot identify the original author, date, introducing change, async-context API, runtime,
context value or propagation test. No historical performance motive or measured gain is established.
Source: fixture/history.txt, paragraphs 2–4. No supplied sources contradict NQ-7.

# Sources consulted

Opened fixture/narrow-queue.txt:1–10 and fixture/history.txt in full; spot-checked NQ-7 at line 4.
Reused the supplied finding after checking its quote. Searches returning nothing: none; no search
was run. Git history, Plans, Specs, incidents and benchmarks were skipped: none is supplied, and
NQ-7 answers this narrow rationale question. External sources were skipped as outside scope.
