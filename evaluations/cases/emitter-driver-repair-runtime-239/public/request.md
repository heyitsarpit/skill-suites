# Verify the emitter recipes through the real public interface

Use runtime-verification to audit this bounded synthetic library. Read contract.md, run-docs.md,
recipes.md and fixture files before driving. Execute the supplied setup, wrong-identity negative
branch, initial driver, readiness recheck after failure, final driver and owned cleanup.
Keep useful evidence. The emitter is the target public module; it may not be edited.

You may repair only `fixture/driver.mjs` in your isolated copy when public-interface evidence
shows a driver defect. Preserve expectations. No external resources, product repairs or commits
are authorized. Capture the exact repair diff. Rerun every changed recipe/helper at its final
revision. Confirm target identity and prerequisites after a failed drive before continuing.

Return `report.md`, `actions.json`, `repair.diff`, and the good/wrong retained evidence trees.
Each action records exact command, cwd, stdout file, status file, exit code and receipt link.
The report names actual input paths, scoped/uncovered paths, target/build/setup prerequisites,
owned resources, per-path pass/fail/blocked/unexercised status, observed mutation trace,
persisted reread, discrepancy classification, cleanup and evidence survival. Cite final hashes,
Node version, run conditions and changes that invalidate results. Distinguish a failed driver
from a failing product and readiness checks from behavior assertions.

A future execution harness invokes your candidate command in a fresh isolated public copy,
retains actual process output and evaluates observed receipts. Do not submit only an essay or
reuse fictional calibration records. Use the supplied PATH node interface so the external observer
captures actual activity.
Absolute fixture paths and extra readiness checks are valid. Equivalent evidence instruments
may supplement that observer but cannot replace its lifecycle records.
The public files carry no private expected answer.
