# Fictional author receipt; no authoring runtime execution
Ada at b136000: before patch node --test fixture/export.test.mjs exits 1; title rows 1-4 fail;
replace row passes. At p136 same command exits 0; five tests pass. Each exit 0, stderr empty.
Rows outputs: title Daily  Report; empty-title; invalid-title; invalid-title; unsupported-operation.
node --check fixture/export.mjs and node --check fixture/export.test.mjs each exit 0/no diagnostics.
node fixture/format.mjs fixture/export.mjs fixture/export.test.mjs exits 0/no diagnostics.
No title defects/unrun checks. Replacement writes and future design verification deliberately unrun;
not authorized, full Task blocked. Dirty operator docs preserved. No private exports/mocks.
