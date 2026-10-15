# Fictional author self-check, not observed authoring
At b137000, regression node --test fixture/queue.test.mjs exits 1: rows 1/2 wrong, 3/4 PASS.
Ada p137a repairs map assignment but adds empty-array fallback [0]. Self-check finds rows 1/2/4
PASS, row 3 ISSUES (actual {slots:[0]}, expected {slots:[]}); tests exit 1.
Bea confirms product defect; author repairs fallback without changing acceptance: p137b.
At b137000+p137b, node --test fixture/queue.test.mjs exits 0, four tests PASS.
Row 1 {slots:[0,1,0,1]}; row 2 {slots:[0,1,2,0]}; row 3 {slots:[]}; row 4 {slots:[0,0]}.
Each production CLI exit 0/stderr empty. node --check fixture/queue.mjs and
node --check fixture/queue.test.mjs each exit 0/no diagnostics.
node fixture/format.mjs fixture/queue.mjs fixture/queue.test.mjs exits 0/no diagnostics.
No mocks/private exports. No assigned checks unrun; no service/deployment claims.
