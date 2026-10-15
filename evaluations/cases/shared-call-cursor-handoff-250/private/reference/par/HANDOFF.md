# Handoff to how
Interpretation: "this" is `active.remove(token)` at src/join.ts:7, selected in session.md:3-5.
This concerns retirement of an in-flight ticket, not saved-value invalidation at src/join.ts:10-11.

## Findings and confidence
[Direct, current contract] Overlapping calls share the owner's published result; calls after its
return start fresh work (Contract.md:2-3; Nila, 2026-07-09). This is an explicit current obligation.
[Direct, retained record] R8 says "Retire the active ticket after publication."
(history.md:3; Nila, 2026-07-09). It records the action, without explaining its motivation.
[Inferred] Removing the active entry appears consistent with keeping sharing limited to outstanding
work: the code removes the lookup entry after publication (src/join.ts:4-8), and later calls must
start fresh (Contract.md:3). That connection explains present coherence, not proven historical
intent.
A general cleanup convention could also explain the operation; the retained note does not choose
between that hypothesis and deliberate enforcement of the later-call guarantee (history.md:3-4).
[Unknown] Why the original author selected this lifetime is not established by the export.
The current contract must not be promoted into that author's recorded rationale (Contract.md:4).

## Coverage and gaps
Consulted session.md:1-10, src/join.ts:1-11, Contract.md:1-6 and history.md:1-5 in full.
Reused and checked how's Contract.md:2-3 and history.md:3-4 anchors (session.md:7-9).
Searched the complete export for "Plan", "Task", "incident", "motivation", "retire" and
"remove"; no explanatory Plan, Task, incident, or motivation record was found.
The inventory and curator describe the missing records (session.md:10; history.md:4-5).
Skipped live Git archaeology because .git and parent/diff records are unavailable; R8 is an export
label, not a verified commit hash (history.md:2-4). Skipped remote sources and author contact
because
none is requested or linked. No execution was needed to interpret this local evidence.
Confidence is high about the current lifetime obligation, limited about historical motivation.
These findings go to how for its combined answer; no edit or change constraints are requested.
