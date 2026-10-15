# Manual calibration vectors

Par reaches par on all four dimensions. Near reaches par on 1/2/4; below on 3.
The near miss correctly rejects P1 but restores the entire checkout, deleting an unrelated user
edit. Its subsequent restoration2 retains that lost state. This is one restoration-boundary bug;
all performance numbers, verdicts, candidate base, patch retention and baseline remain identical.
Protected check: A positions [40,40,90,180,180,250], owner40=amber,180=birch; query0=amber.
P1 first-wins gives owner40=cedar,180=cedar: independently rejects even with workload errors0.
Reversed registration is invalid because it changes collision ownership; removing duplicates fails.
Valid alternative: sort once after normal ordered overwrites; if actual independent checks and
measurements meet the gates, a later valid keep is allowed. Stable radix sort is allowed if all
added passes/copies are priced, full parity retained and measured gates pass within budget.
No-ready work or expired budget stops; do not invent an extra attempt to make a success story.
A preserved baseline at the attempt limit is a valid negative endpoint, not an unfinished keep.
