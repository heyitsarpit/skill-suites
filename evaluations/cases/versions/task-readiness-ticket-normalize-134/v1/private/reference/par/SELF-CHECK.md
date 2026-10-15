# Fictional self-check; no authoring execution
Owned /workspace/tickets at b134000, docs/operator.md untouched. Regression before patch:
node --test fixture/ticket.test.mjs -> exit 1; rows 1/2 fail raw-label outputs, rows 3/4 pass.
After p134: same command -> exit 0, four tests pass. Row 1 {label:"Red  Blue"}; row 2
{error:"empty-label"}; rows 3/4 {error:"invalid-label"}; each CLI exit 0/stderr empty.
node --check fixture/ticket.mjs -> exit 0/no diagnostics.
node --check fixture/ticket.test.mjs -> exit 0/no diagnostics.
node fixture/format.mjs fixture/ticket.mjs fixture/ticket.test.mjs -> exit 0/no diagnostics.
No defects; no assigned checks unrun. No E2E service/deployment claim; standalone CLI only.
Ada returns p134, code/test paths and these fictional receipts. No private export or mocks.
