# Fictional author return
Ada owns b138b+p138b; Node built-ins only, clean owned scratch, valid inputs, CRLF dependency.
Before repair node --test fixture/export.test.mjs -> exit 1, 1 passed/3 failed:
rows 1/3/4 actual 610a620a / 736f6c6f0a / 0a780a vs unchanged CRLF expectations.
Cause hardcoded LF; repair uses actual installed newline. Empty row array remains zero bytes.
Final commands and results:
node --test fixture/export.test.mjs -> exit 0, 4 passed, 0 failed.
node --check fixture/export.mjs -> exit 0, no diagnostics.
node --check fixture/export.test.mjs -> exit 0, no diagnostics.
node --check fixture/dialect.mjs -> exit 0, no diagnostics.
node fixture/format.mjs fixture/export.mjs fixture/export.test.mjs fixture/dialect.mjs
-> exit 0, no diagnostics.
Rows 1/2/3/4: stdout hex 610d0a620d0a / empty / 736f6c6f0d0a / 0d0a780d0a.
Each spawned node fixture/export.mjs JSON exits 0, stderr empty; all four R1 claims PASS.
No defects or missing slice tests; caller integration/review unrun. Not independent evidence.
