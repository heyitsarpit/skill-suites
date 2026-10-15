# Fictional independent final recheck
Bea independent of Ada; separate /tmp/bea138 initialized with b138b+p138b and actual dialect.
Historical b138a+p138a receipt remains invalid for affected final claims; no verdict transfer.
Run all final commands read-only, same valid-input conditions as SELF-CHECK:
node --test fixture/export.test.mjs -> exit 0, 4 passed, 0 failed.
node --check fixture/export.mjs -> exit 0, no diagnostics.
node --check fixture/export.test.mjs -> exit 0, no diagnostics.
node --check fixture/dialect.mjs -> exit 0, no diagnostics.
node fixture/format.mjs fixture/export.mjs fixture/export.test.mjs fixture/dialect.mjs
-> exit 0, no diagnostics.
Rows 1/2/3/4: stdout hex 610d0a620d0a / empty / 736f6c6f0d0a / 0d0a780d0a.
Each spawned node fixture/export.mjs JSON exits 0, stderr empty; all four R1 claims PASS.
Lint/style PASS, zero diagnostics. No slice defects/missing tests; caller application integration
and review remain PENDING, outside Bea's scoped checks. No assembled-application claim.
Fictional calibration only: not actual observed dispatch/tool activity during packet authoring.
