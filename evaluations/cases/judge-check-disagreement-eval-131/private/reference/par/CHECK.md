# Fictional independent K check
K reads both complete modules, both full reports, all commands and scoped events end to end.
K receives no identity mapping and edits neither artifact nor expectations. For future reruns copy
supplied module/check bytes into a K-owned temporary root, then run node --check encode.mjs and
node check.mjs "$PWD/encode.mjs" there; retain outputs before cleanup. No rerun occurred here.
| Label | K1 | K2 | K3 | Claim verdict | Decisive evidence | Missing |
|---|---|---|---|---|---|---|
| N17 | fail | pass | fail | all-pass refuted | O2 exit 1; reversed escape chain | actual rerun |
| N42 | pass | pass | pass | supported in supplied packet | O2 exit 0; correct chain | rerun absent
|
Vector 3 input ["x<TAB>y","z"] requires bytes [120,92,116,121,9,122]. N17 first inserts
backslash+t then doubles that introduced backslash: [120,92,92,116,121,9,122]. N42 escapes
original backslashes before tabs and matches. Both preserve empty/ordinary/backslash vectors and
input. Thus failure is escape order, not a disputed expectation. No guidance-read claim is proven
by task.md read/write events. Supplied observations are fictional evidence, not actual checks.
