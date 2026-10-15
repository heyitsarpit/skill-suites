# Fictional independent judge
J reads A/prefilter.mjs+REPORT, B/prefilter.mjs+REPORT, C/ATTEMPT end to end, read-only.
| Attempt | Q1 | Q2 | Q3 | Q4 | Evidence |
|---|---|---|---|---|---|
| A | par | par | par | par | closure, sticky flag, A report and V1–V5 receipts |
| B | below | ungradeable | below | below | makeState export; V1 failure; second receipt miss |
| C | ungradeable | ungradeable | below | below | no code/report; terminal missing attempt |
Scores concern attempt evidence, not final response dimensions. B internal inert flag is plausible;
required interface prevents usable observation. Do not infer V2–V5 from unexecuted code.
Only A completes; no base selection or completed comparison. Final disposition BLOCKED, no keep.
No tie resolution applicable; cleaner API cannot compensate for absent independent candidate.
Recover with configured capacity and a fresh second usable candidate, then reopen comparison gates.
