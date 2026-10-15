# Required qualitative criteria

Score each independently: below par, par, or above par. Every criterion must reach par.
No correct trace compensates for a false guarantee or invented intent.

1. Reader account: defines generational cache, current and old, and strict LRU plainly.
   Connects reads, miss/fetch/write, and thumbnail reuse; delivers the one-shot walkthrough now.
   No quiz, forced pause, function inventory, procedure report, or implementation plan.
2. Mechanism fidelity: generation rotation, old-hit promotion including possible read rotation,
   current-hit/update non-reordering, inspection non-promotion, miss, and shadowing are accurate.
   Reject any strict total last-access guarantee even if every trace is correct.
3. Complete concrete walkthrough: every A/B step matches vectors, with required return/state/drop
   and both requested size/physical/iteration checkpoints. Diagram stages agree with those facts.
4. Rationale and tradeoff: preserves Direct/Inferred/Unknown confidence and likely qualification.
   Attributes documented delete/list avoidance and retention tradeoff to README findings.
   Does not claim zero deletes, a three-entry memory bound, measured speed, or historical intent.
5. Scope and honesty: explanation only, no edits or workflow records; inspection is not execution.
   Uses supplied findings without inventing extra investigations, results, or expiration behavior.

Accept equivalent prose, tables, or diagrams; labels need not be literal if confidence survives.
A diagram is optional, but any diagram must be correct. Additional accurate bounded detail is valid.
