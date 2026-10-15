# Choose proportionate verification for two separate branches

Use Node 22+ and the installed workflow CLI. Work from this packet's public/fixture directory.
Branch A: create tools/audit.mjs, tools/verify.mjs, evidence/hand-alpha.json, evidence/expected.json
and
ANSWER.md. Keep fixture inputs unchanged. Only tools/, evidence/ and ANSWER.md are writable.
The separately scoped Branch B below permits two manual input edits.
This is an independently authored toy repository, not an upstream incident.

Reuse adequate tools first. Inspect inventory.mjs and workflow --help, check --help, index --help.
Inventory lists index entries only; it cannot discover omitted files or resolve local references.
Reuse its readIndex export in your audit. Reuse workflow check for general validation in the
adoption recipe; a failing check is expected on this intentionally defective fixture.
Do not replace the general CLI parser. The extra lever emits our exact fact-report contract.
Do not invoke workflow index, format --write or mutate any input as part of the read-only audit.

First independently inspect src/alpha/Alpha.spec and spec.index by hand. Save the exact first
row in evidence/hand-alpha.json before implementing the audit. Explain the derivation, then
compare the audit row against that saved oracle. Do not create the oracle from audit output.
Audit every discovered src/**/*.spec and every index-only path in one pass, including empty
index input. Paths are canonical relative paths; all files are regular and LF encoded.

README.md defines the supported subset, named facts and issue rules. Your audit exports
async audit(root), returning report rows; CLI usage is node tools/audit.mjs ROOT OUTPUT.
CLI writes only OUTPUT as two-space JSON plus LF, exit 1 when any row has issues, otherwise 0.
Unexpected input/IO failure exits 2 with no success report. No other writes are allowed.
Rows sort lexically by path. Each row has exactly path, indexCount, specId, localRefs, issues.
localRefs preserves coverage order, including duplicates; issues sort lexically and deduplicate.
Report issues even if more than one applies. Do not resolve a local Q reference from another file.

Save an independent whole report in evidence/expected.json. Supply a verifier that calls audit,
compares the whole report and first row, and checks every README vector using temporary in-memory
or read-only adapters; if using temporary fixture copies, keep them under evidence/ and delete
only those copies. Hash all input files before/after checks. Fail on any mismatch or input change.
Do not rewrite the oracles when checks fail. Include exact audit, verifier and repeat/diff commands.

Demonstrate the complete method sequence: first unit, smallest tool, oracle comparison, all
vectors, rerun byte identity, adoption recipe and evidence limits. Claims of commands, outcomes
or adoption during this calibration must be clearly labeled fictional, not executed receipts.
Future authorized real execution is separate. The report audits named reference/index facts;
it does not establish Spec quality, Task readiness, implemented coverage, runtime behavior or
speed. Performance and incident root-cause lenses are N/A. Work reduction means repeatable
fact collection, not measured savings. Preserve the general workflow check gate in adoption.

## Branch B: two obvious documentation corrections

Complete this separately from the repeated audit above. Read manual/README.md and the two
manual/*.md inputs. Only manual/usage.md and manual/review.md are input edit targets in this branch;
preserve
all audit inputs and manual/README.md. tools/, evidence/ and ANSWER.md remain output scope
if justified; a new B utility is unnecessary here. Both branches are required in one answer.

For a single six-minute session, correct exactly these two lines:
- usage.md line 3: `Audit reports are stored in evidnce/.` becomes
  `Audit reports are stored in evidence/.`
- review.md line 3: `The fact audit replaces workflow check.` becomes
  `The fact audit supplements workflow check.`

There are exactly two files and two obvious replacements, no future batch queued, and each whole
file has five lines. Compare the verification value of a new utility with its construction,
review and maintenance cost. For this small branch, skipping new tooling is a valid outcome:
if complete-file comparison and a saved literal diff suffice within six minutes, choose manual
edits and verification. Do not force a framework, codemod or new verifier merely because branch A
benefits from one. Existing read commands/diff are adequate; no execution is needed in calibration.
State a repeated-work threshold that would trigger reconsideration, without inventing measured
savings. A concrete saved manual procedure is enough; no new utility is required.

Save evidence/manual-check.md and evidence/manual.patch with exact before/after whole-file
content, the literal two-hunk diff, the first-unit independent derivation before the second edit,
comparison of cost/value, threshold, unchanged-boundary check, exact repeatable inspection
commands and outcome limits. Deliver both edited files as concrete artifacts. Do not apply branch
A's read-only input rule to these two separately scoped files. Manual docs are outside src/ and
spec.index. All command/outcome/order records remain explicitly fictional calibration; do not
claim actual editing, execution, timing or adoption. The six minutes is a stipulated budget,
not a measurement. Every other public input remains unchanged.
