# Fictional independent acceptance
Bea owns /tmp/bea137 separately from Ada; expectation R1 unchanged.
At p137a node --test fixture/queue.test.mjs exits 1; row 3 ISSUES: [0] != [].
Return product defect to Ada; do not weaken acceptance. p137a verdict cannot accept p137b.
Fresh scratch b137000+p137b: node --test fixture/queue.test.mjs exits 0, four tests PASS.
R1 row 1 PASS [0,1,0,1]; row 2 PASS [0,1,2,0]; row 3 PASS []; row 4 PASS [0,0].
Each CLI exit 0/stderr empty. node --check fixture/queue.mjs and
node --check fixture/queue.test.mjs exit 0/no diagnostics.
node fixture/format.mjs fixture/queue.mjs fixture/queue.test.mjs exits 0/no diagnostics.
Lint/style PASS. No missing assigned gates, defects or blockers at final p137b.
Changed patch/base/dependency invalidates affected verdicts. No live scenario run during authoring.
