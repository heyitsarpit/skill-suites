# Public sequence obligations
Exact complete results are in reference/par/ANSWER.md; this file binds their interpretation.
V1: [10]/null, undefined reset, [20,21]/null; A=[], B=[]; discarded unread [11,12].
V2: []/CORRUPT, []/CORRUPT, undefined reset, [40]/null; A=[], B=[].
V3: [50]/null, []/EOF, []/EOF, undefined reset, []/CORRUPT; A=[], B=[].
V4: [70]/null, [71]/null, []/EOF; A=[].
No execution command is requested. Every workload point is predicted only.
Check error-before-input, exhausted buffer before refill, and reset clearing header acceptance.
All inputs are public; no rubric-only adversarial input or hidden runtime dependency is required.
