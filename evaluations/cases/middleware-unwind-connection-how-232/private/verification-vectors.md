# Public binding vectors

Output 1 binds C1; output 2 and D1/U1/E1 bind C2; output 3 binds C3.
Output 4's sections and diagram bind C5; all S/R/E/T points and direct questions bind C4/C5.

S: resolves context; outer:before, leaf, publish:leaf, outer:after; leaf/true/null.
R: resolves context; outer:before, leaf, publish:leaf, outer:after, recover:repeat-next,
publish:recovered; recovered/true/repeat-next. leaf runs once.
E: resolves context; outer:before, leaf, recover:offline, publish:recovered, outer:after;
recovered/true/offline. outer resumes; ordinary outer return is suppressed.
T: rejects string offline; outer:before, leaf; internal null/false/null, not returned context.

The recovery=true argument reaches publish, bypassing finalized. CONNECTION has no implementation.
These are manual static deductions. No workload, command, measurement, or observed trace exists.
