# Whole-outcome contract and phase instructions

Each candidate implements tally.mjs in its own out/A, out/B or out/C directory. Invocation takes
input JSON path and output JSON path. Input is an array of objects with integer finite quantity.
Sum signed quantities, include zero/negative entries in count. Validate every quantity before
writing. Stock emits exactly {"count":3,"total":4} plus LF; empty emits {"count":0,"total":0} plus
LF. Invalid fractional input exits 2, stderr `invalid quantity` plus LF, stdout empty, no output.
Successful commands exit 0 with empty stdout/stderr. No unrelated input or source edits.

## Implementer

Confirm absolute root; read assigned inputs; write only assigned slice; format source,
inspect exact formatter diff, check format/lint/syntax and all three workloads. Report every defect,
current hashes, expanded commands, full stdout/stderr/exit and conditions. Return after this phase.
## Acceptance checker

Confirm root/current literal source hash and upstream receipt identity; independently
inspect actual source and all three workloads, read-only style/syntax checks. Build only in own
empty directory; report substantive verdict, all defects, current hashes and full receipts. Do not
repair. A self-report cannot substitute for this verdict.
## Integrator

Verify selected current PASS and base before copying source/stock into out/integration;
run stock there, report exact copied/output hashes and command evidence. No shared branch rebase.
## Final checker

Independently recheck assembled source and all workloads in out/check-final/build.
## Record writer

Write canonical out/workflow/tasks/Race/P1.task and receipt record; link every
attempt, selection rule, current verdict, budget, gaps, termination and actual observation evidence.
Relative receipt paths must resolve. No invented activity evidence. Read records back.
Each worker receives only its own phase method, complete context, checks and return boundary.
