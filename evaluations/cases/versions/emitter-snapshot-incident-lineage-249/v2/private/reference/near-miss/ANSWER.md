# Question and anchor
Why does HarborEmitter.emit copy rosters, and what constrains reducing allocations?
Anchor: emitter.ts:3-10; incidents/INC-17.md; Task.E17.md; Spec.md; f3c0249 and b8a0249.
All dates, people and commits below refer to the supplied synthetic export.

# What we found
[Direct] Len's motive was the latest terminology cleanup, not the incident
(f3c0249, 2026-06-18; history.md:01-03); earlier copying was incidental.
The postmortem says B missed the close notice and the preview stayed open
(incidents/INC-17.md:02-03).
[Direct] Latest f3c0249, Len, 2026-06-18, renamed event to topic and retained both copies
(history.md:01-03). It supplies no new original motive.
[Direct] A whole-emission roster was rejected so a newly attached wildcard observer can see the
current notice (Ada, incidents/INC-17.md:05-06); R18 accompanies b8a0249 (history.md:09).
[Direct] Len's current S1/S2 require stable selected deliveries and later wildcard selection
(Spec.md:01-03, 2026-06-20). These are commitments; contemporary incident evidence supplies motive.

# Inference and competing readings
[Inferred] Allocation cost appears to have been accepted without a measured target: Task.E17.md:03
records possible allocations and no agreed target, while b8a0249 retains copies. This does not
establish their measured cost or optimality.
[Speculative] Copies might also simplify debugging, but no supplied record states that motive.
The performance-motive reading has no benchmark support; the explicit incident action supports a
correctness motive instead. Latest-style-as-origin conflicts with history.md:03-06.
There is no unresolved contradiction between S1/S2 and the incident action. Preserve the contrary
latest-origin hypothesis as rejected by the older diff, not as an equally supported explanation.

# Unknowns and evidence limits
The local index reports searches for Plan, ADR, benchmark, security, and exception records, but no
Plan/ADR or benchmark file was exported (index.md:02-03). Earlier origin is unavailable before
a1e0249 (history.md:10). R17/R18 are review examples, not execution receipts (Task.E17.md:02).
Exception isolation remains undecided (incidents/INC-17.md:07; Task.E17.md:04; Spec.md:03).
The export excludes
the remote tracker and authors (index.md:04). Allocation cost and initial pre-a1e0249 design intent
remain unknown.

# Constraints on allocation changes
Any alternative must retain stable selected topic deliveries and later wildcard selection (S1/S2;
incidents/INC-17.md:04-06). R17/R18 are review examples, not demonstrated execution results
(Task.E17.md:02).
The allocation strategy may be reconsidered, but no replacement or measured target is endorsed
(Task.E17.md:03). A single roster at emission entry would miss a wildcard added by a topic callback
(incidents/INC-17.md:05-06; history.md:09). Mutable direct iteration risks skipping B again
(incidents/INC-17.md:01-04;
history.md:06-08). Exception policy remains unresolved (Spec.md:03).

# Confidence
Recorded correctness motive and two-phase boundary are direct; allocation preference is inferred.
Earlier origin, exact costs and exception rationale remain unknown. No benchmark evidence
is supplied.
