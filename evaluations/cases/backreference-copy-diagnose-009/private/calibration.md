# Static anchor calibration

These complete answers are manually inspected artifacts, not model trials or runtime results.
Public request bytes are copied identically into both REQUEST.md files.

| Gate | Complete par | Complete near miss |
|---|---|---|
| C1 | par: status, identity, conditions and exact wrong bytes | par: unchanged |
| C2 | par: i=2 source dependency traced to index4 | par: unchanged |
| C3 | par: concrete alternatives and control limits | par: unchanged |
| C4 | par: one trace with predicted outcomes | par: unchanged |
| C5 | par: forward expansion and retained boundaries | below par: frozen source cannot repeat |

The sole consequential difference is the repair-direction sentence. All nonbug prose is identical.
The near miss diagnoses the mechanism correctly but recommends the same snapshot semantics that
cause it. On A it would retain [51,52,00,00,00,00], still yielding zeros at indices4..7.
Par satisfies every required gate independently; near miss fails overall because C5 fails.
Alternative valid anchors may describe seed repetition or a proved progressive-copy strategy.
Partial excerpts are not complete passing answers; no performance or execution claim follows.
