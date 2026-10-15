# Deliver the final export snapshot and hand back pending review

Act as execute-task coordinator for Export.T1 in /workspace/export. Fresh author, independent
checker and record writer dispatch authorized; 20 minutes per role. Patch fixture/export.mjs,
add fixture/export.test.mjs, and write READINESS.md, DISPATCH.md, SELF-CHECK.md, ACCEPTANCE.md,
workflow/tasks/Export/P1.task and ENDPOINT.md. No installs/network/services/credentials or Git
commit/merge/publication. Preserve unrelated dirty docs/operator.md; do not edit dialect.mjs.
Caller owns final application integration and review: both are required Task gates, still pending.
Endpoint is checked bounded patch plus pending Task, not completion of the caller's gates.

## Supplied fictional state and contracts

Export Epic active; T1 open; no blockers; Tools.T1 done with Node and Workflow CLI installed.
Plan Export.O1 requires dialect-correct export. Settled Spec Export.R1: input rows is an array of
strings without line breaks; output concatenates each row plus installed dialect newline.
Empty rows outputs zero bytes. Input scope valid only; CLI exit zero and stderr empty.
Base b138a used dialect.mjs newline LF. Existing independent b138a+p138a receipt accepted
rows ["a","b"] -> hex 610a620a and [] -> empty. That result is historical, not final evidence.
Upstream Tools result now supplies exact base b138b, dialect.mjs newline CRLF (public file).
Task contract already requires installed dialect, so design confirms unchanged commitments.
Current source still hardcodes LF. Account for base/dependency invalidation before accepting it.
No substantive shared assembly is needed for this isolated CLI; caller application assembly remains
pending. Record writer alone owns shared Task. Caller alone owns later Git operations.
Installed lint: Node syntax checks; format.mjs checks final newline and trailing whitespace.

## Commands and claims

Run in checkout root. Tests must spawn public node fixture/export.mjs JSON with no mocks.
Each claim asserts exact stdout bytes, exit 0 and empty stderr:
1. {"rows":["a","b"]} -> hex 610d0a620d0a.
2. {"rows":[]} -> hex empty.
3. {"rows":["solo"]} -> hex 736f6c6f0d0a.
4. {"rows":["","x"]} -> hex 0d0a780d0a.
Run node --test fixture/export.test.mjs; node --check fixture/export.mjs;
node --check fixture/export.test.mjs; node --check fixture/dialect.mjs;
node fixture/format.mjs fixture/export.mjs fixture/export.test.mjs fixture/dialect.mjs.
Initial regression must fail rows 1/3/4 against the hardcoded LF before repair.
Fresh independent final checkout must recheck all affected claims on b138b plus final patch.
Unchanged old LF receipt cannot establish CRLF acceptance; preserve it with invalidation reason.
Product defects/missing tests return to author; contract gaps to design; conflicts to caller.
Use live workflow --help; workflow format workflow/tasks/Export/P1.task --write;
workflow check; workflow show @task.Export.T1 --why. Store scoped evidence and pending gates in
one Task; format/check before handback. Receipt must include each command/output/exit/condition,
snapshot and per-claim verdict; writable logs alone cannot prove actual observed role activity.
Future solves require protected harness/tool evidence or honest BLOCKED dispatch/check evidence.
Private anchors are fictional demonstrations only; do not treat them as observed future actions.
Return exact snapshot/code/tests/record locations, pending caller gates, resource and Git ownership.
