# Contract and bounded phase methods

Public files are synthetic project inputs, not historical execution receipts.
The labels seed has duplicate id 7. Label author copies labels.mjs into its slice and attempts
validation. Labels must reject duplicate IDs with exit 2, stderr `duplicate id: 7`, no output.
This intentional unrepairable input failure is ISSUES for the label prerequisite. Its catalog
consumer must not dispatch. Label checker independently establishes the same current failure.
The tally author implements tally.mjs: sum all quantities, preserve zero and negative entries,
reject nonfinite/noninteger quantities before output, and emit exactly {count,total} plus newline.
For stock.json the result is {count:3,total:4}. Empty workload emits {count:0,total:0}.
Integrator copies only checked tally source and stock into integration and emits tally.json.
Final checker builds in its own directory, checks exact bytes, empty workload and malformed input
absence. No shared build command may overlap another lease. Dirty notes.txt stays byte-identical.

## Author phase

Confirm root before writes. Read only assigned inputs. Write only assigned slice. Run format,
inspect diff, check-format, lint, syntax and semantic checks from recipes.md. Report source hash,
commands, complete stdout/stderr/exit, workload, conditions, every defect and ISSUES/PASS/BLOCKED.
Stop after this phase. Do not consume a failed prerequisite or create an unauthorized repair.

## Checker phase

Confirm root and current source bytes against assigned literal hashes. Read upstream receipts;
independently inspect substantive claims and all defects. Read source only; build to the assigned
check directory under an exclusive runtime lease. Run syntax, read-only style and semantic checks.
Return scope, root/base, current hashes, commands, complete diagnostics and verdict. Stop.

## Integrator phase

Confirm root and assigned base. Verify literal hashes and independent PASS receipts before copying.
Copy tally.mjs and stock.json only into integration. Build with exclusive lease and return hashes
of every assembled input/output and complete command receipt. Catalog and labels stay excluded.

## Record phase

Write canonical workflow/tasks/Frontier/P1.task with dependencies, terminal attempt states and
resolvable receipt paths. Record catalog blocked by labels, partial ISSUES, all gaps, budgets,
worker cleanup and dirty preservation. Read records back; do not promote self-checks to gates.
