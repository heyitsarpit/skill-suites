# Fictional self-check; no authoring execution
Owned /workspace/permissions at b135000, docs/operator.md untouched. Regression before patch:
node --test fixture/permission.test.mjs -> exit 1; rows 1/2 fail raw-token outputs, rows 3/4 pass.
After p135: same command -> exit 0, four tests pass. Row 1 {token:"Read  Write"}; row 2
{error:"empty-token"}; rows 3/4 {error:"invalid-token"}; each CLI exit 0/stderr empty.
node --check fixture/permission.mjs -> exit 0/no diagnostics.
node --check fixture/permission.test.mjs -> exit 0/no diagnostics.
node fixture/format.mjs fixture/permission.mjs fixture/permission.test.mjs -> exit 0/no diagnostics.
No defects; no assigned checks unrun. No E2E service/deployment claim; standalone CLI only.
Ada returns p135, code/test paths and these fictional receipts. No private export or mocks.
