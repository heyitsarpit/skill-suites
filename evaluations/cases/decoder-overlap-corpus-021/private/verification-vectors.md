# Binding checks derived from public requirements

V1 overlap: [8,0,2,65,66,1,2,6] => bytes [65,66,65,66,65,66,65,66].
V2 repeat: [5,0,1,90,1,1,4] => bytes [90,90,90,90,90].
V3 separate: [4,0,2,3,7,1,2,2] => bytes [3,7,3,7].
V4 short: [3,0,3,8,9] => error truncated.
V5 zero: [3,0,1,4,1,0,2] => error copy.
V6 size: [3,0,2,1,2] => error size.
V7 mutate prior corpus encoded and expected; new build still equals all six hand expectations.
V8 same-process consecutive builds equal; separate CLI reruns produce identical evidence bytes.
V9 injected decoder returns wrong last overlap byte at correct length; audit overlap pass false.
V10 injected decoder replaces error with wrong; audit short pass false; CLI mismatch exit 1.

Every vector tests a named public obligation. None requires upstream Snappy encoding compatibility.
V8 and V10 CLI aspects are future execution checks; static inspection only predicts them here.
