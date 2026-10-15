# Findings for the change-impact caller

G1 is resolved by static inspection of fixture/tiles.mjs; no workload was executed.
Reuse F1-F4 from fixture/findings.md. F1 remains supplied integration context, not a traced caller.
Files newly inspected for G1: fixture/tiles.mjs, read and insert paths.

read checks recent first (lines 21-22); a hit returns the value without insertion or rotation.
An older hit removes its row from older, then inserts it into recent (lines 23-27).
A miss returns null without mutation (lines 23-24).
insert fills recent and, at width, records all remaining older keys in dropped before replacing
older with recent and clearing recent (lines 6-12). Thus an older read cannot rotate generations.
The promoted row is removed before the old generation's dropped keys are collected.

These are complete static predictions for the P sequence, a fresh tileStore(2):

| Point | Result | recent | older | dropped |
| --- | --- | --- | --- | --- |
| P1 | void | [["oak","O"]] | [] | [] |
| P2 | void | [] | [["oak","O"],["elm","E"]] | [] |
| P3 | O | [["oak","O"]] | [["elm","E"]] | [] |
| P4 | O | [["oak","O"]] | [["elm","E"]] | [] |
| P5 | E | [] | [["oak","O"],["elm","E"]] | [] |
| P6 | E | [["elm","E"]] | [["oak","O"]] | [] |
| P7 | null | [["elm","E"]] | [["oak","O"]] | [] |

The B sequence uses a separate fresh tileStore(2):

| Point | Result | recent | older | dropped |
| --- | --- | --- | --- | --- |
| B1 | void | [["oak","O"]] | [] | [] |
| B2 | void | [] | [["oak","O"],["elm","E"]] | [] |
| B3 | void | [["ash","A"]] | [["oak","O"],["elm","E"]] | [] |
| B4 | O | [] | [["ash","A"],["oak","O"]] | ["elm"] |
| B5 | null | [] | [["ash","A"],["oak","O"]] | ["elm"] |

B4 promotes oak, fills recent, and drops elm before replacing older. B5 confirms the miss.
P5 fills recent through an older promotion. Both old rows have already been removed,
so the rotation records no drops. P6 is another older hit after that rotation.
An older promotion can drop other keys when the prior recent generation is one row short
and older still contains other rows; insert's dropped collection has no exemption for them.

Removing older promotion does not preserve current generation advancement and retention.
It removes read-driven filling of recent and the possible rotation/drop effect. That fact
belongs in the caller's assessment; it does not decide whether the replacement is acceptable.

Remaining gaps: no non-promoting implementation, integration source or intended retention Spec
is supplied. Actual caller impact and acceptance require those inputs and a future real check.
Historical motivation and observed runtime results remain unestablished.
Return this bounded ledger to change-impact; the caller owns synthesis and change placement.
