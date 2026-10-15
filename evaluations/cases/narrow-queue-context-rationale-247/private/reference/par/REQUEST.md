# Why queue the wake-up instead of the task?

Why does NarrowQueue store a wake-up callback instead of the task itself?
I suspect this was chosen for speed. Answer the rationale question from the supplied packet.
Reuse the cited note when it answers the question; a full repository search is unnecessary.
Give cited recorded rationale, separately labeled implementation inferences, confidence and gaps.
Report sources consulted, searches returning nothing, and skipped sources with reasons.
Do not write a Spec, patch files, run code, or give a full runtime tutorial.

## Inputs and scope

Read `fixture/narrow-queue.txt` and `fixture/history.txt`. These are original fictional records.
Line numbers printed in narrow-queue.txt are citation anchors, not executable source.
The history note describes packet availability, not an upstream Git commit history.
The supplied finding is: the NQ-7 comment at narrow-queue.txt:4 directly addresses the choice.
Verify the cited text before reusing it. No external source is needed or authorized.

## Method and return interface

Use one worker with combined investigator and synthesizer responsibilities for this narrow question.
Give it the question, supplied finding, both fixture paths, and a bounded local comments angle.
Require citation spot-checking, recorded intent versus inference, and missing evidence reporting.
Return the worker's cited answer with only light clarity edits, plus `METHOD.md` recording the
assignment, evidence reused, sources opened, citation check, and worker result location.
Actual worker dispatch is required for future use; self-written logs are not activity proof.
If dispatch is unavailable, report blocked activity and return the bounded answer with that limit.
Actual observed dispatch belongs in protected runner evidence, outside candidate-writable files.
Stop after `ANSWER.md` and `METHOD.md`. No broad investigation or workflow artifact is needed.
