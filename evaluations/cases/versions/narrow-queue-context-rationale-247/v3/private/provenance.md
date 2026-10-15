# Source and method separation

Case 247 follows why map P2: explain the queue async-context preservation comment.
Actual technical source: evaluation-sources/p-limit/index.js, revision
 a8a6fbec4e0e866d6d779b10889bb4f5567e70eb, inspected statically at lines 50–63.
Lines 53–54 explicitly say to queue the internal resolve function instead of run to preserve
asynchronous execution context. Lines 55–58 supply the resolver/continuation structure.
This source says nothing here about a measured speed gain or a particular context API.
No source code, workload, benchmark, candidate, worker or harness was executed.

The public packet is independently authored fictional prose and pseudo-implementation under CC0.
It uses original names, abstraction and wording; it is not an upstream excerpt or invented Git log.
Fictional NQ-7 is not attributed to Sindre Sorhus and has no invented author, date or commit.
The private source license retains the upstream MIT notice separately from the public dedication.
Method root is /Users/arpit/Developer/workflow/skills at
83bbf9d2a64c71875d5cce0c06ad967c212a2a04. Method text is not copied or relicensed.
The combined-worker role follows why's narrow branch. Source-guide broad-search suggestions yield
to explicit supplied-evidence reuse and bounded scope. Complete calibration records stay private.
Future candidate activity must be observed by the runner or honestly blocked.
No license is asserted for the method repository; no root LICENSE was found during authoring.
