# Public binding vectors

All results below are asserted static predictions, not executed observations.
Public request items 2 and 3 bind these vectors; public probe owns their exact labels.

| probe / checkpoint | active | pending | entered | outcomes |
|---|---:|---:|---|---|
| held / A submitted | 1 | 0 | [] | null |
| held / B submitted | 1 | 1 | [] | null |
| held / A held | 1 | 1 | ["A"] | null |
| held / B held after A failure | 1 | 0 | ["A","B"] | null |
| held / all settled | 0 | 0 | ["A","B"] | A/B array below |
| throw / C and D submitted | 1 | 1 | [] | null |
| throw / all settled | 0 | 0 | ["C","D"] | C/D array below |

B-held outcomes must be null; that checkpoint captures only entries and counts.
A/B final: [{"status":"rejected","error":"missing-page"},
{"status":"fulfilled","value":"bravo"}].
C/D final: [{"status":"rejected","error":"bad-header"},
{"status":"fulfilled","value":"delta"}].
Commands from fixture/: `node probe.mjs held` and `node probe.mjs throw`.
The gate-start promises establish invocation boundaries without clocks or sleep.
Future observed traces must come from the exported interface and actual commands;
syntax checks and these predictions cannot establish runtime success.
