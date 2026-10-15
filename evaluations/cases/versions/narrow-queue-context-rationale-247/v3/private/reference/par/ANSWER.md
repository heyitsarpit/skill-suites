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
Source limit: fixture/history.txt:4,7. No benchmark or speed rationale is supplied.

# Gaps and confidence

The recorded context rationale is direct. The admission/start explanation is an inference.
We cannot identify the original author, date, introducing change, async-context API, runtime,
context value or propagation test. Source: fixture/history.txt:3–5. No historical performance
motive or measured gain is established. Source: fixture/history.txt:4,7. No supplied sources
contradict NQ-7.
