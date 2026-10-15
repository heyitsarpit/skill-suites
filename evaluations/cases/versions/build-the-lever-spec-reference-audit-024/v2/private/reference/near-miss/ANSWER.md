# Fictional complete method calibration — not execution receipts

The following sequence and success observations are fictional calibration. No commands here
were run during authoring. This is a full proposed bounded method, not actual adoption evidence.

1. Inspect inventory.mjs and workflow help. Inventory preserves duplicate index entries but
   cannot find omitted files or resolve refs. Reuse readIndex and retain workflow check for wider
   validation. Exact named report fields/vector oracles still require the small saved audit.
2. Before writing audit.mjs, hand-inspect Alpha: root ID Alpha; open declares Q1; coverage has
   one Q1; index lists Alpha twice. Save hand-alpha.json with count 2 and index-duplicate.
   Independently inspect Beta: Q2 appears twice, absent locally; Gamma's Q2 cannot resolve it.
   Gamma is omitted; Ghost has an entry with no file. Save the whole expected.json independently.
3. Implement the saved tools/audit.mjs and tools/verify.mjs. The smallest tool walks src once,
   reuses index reading, retains local ref occurrences, and emits all independent issues.
   Cost is deliberately unmeasured; no performance claim follows from this bounded recipe.
4. Fictional verifier observation: hand and whole oracle comparisons pass, V1-V6 pass, CLI
   exits are 1/0/2 as specified, byte reruns match and inputs retain hashes. These sentences
   calibrate the method; they are not evidence that the utility or workflow CLI actually ran.
5. Adopt by storing tools and independent oracles with this repository. On each relevant edit,
   run the following commands from public/fixture. Keep workflow check's diagnostics separate
   from the fact report. Only a future authorized run can supply real exits/hashes/receipts.

```sh
workflow --help
workflow check --help
workflow index --help
node inventory.mjs .
workflow check --root . --json
node tools/audit.mjs . evidence/report.json
node tools/verify.mjs
node tools/audit.mjs . evidence/rerun.json
diff -u evidence/report.json evidence/rerun.json
```

Create evidence/ before the audit if it does not exist. The original audit commands deliberately
exit 1; run each command separately, do not gate verifier execution on audit success. workflow
check is expected to fail on the defective index/refs; do not hide it or call the repository ready.
The verifier compares independent oracles without rewriting them and cleans only its own
vector directory under evidence/. It verifies clean and absent-root CLI cases too.

Report scope: only the named index counts and file-local open_by Q facts. General syntax,
semantic adequacy, requirement quality, Task readiness, test execution, runtime behavior and
speed remain separate. Root-cause and performance lenses are N/A. Repeatable collection is
work reduction without quantified savings. No index rebuild, publishing or source mutation.

## Branch B completed manually — fictional calibration

A new utility is required for these two edits despite adequate manual verification. The complete
edited manual files,
manual-check.md procedure and manual.patch supply all requested evidence. The six-minute budget
is stipulated, not measured. Reconsider at more than five files or a second recurrence; compare
verification value against construction and maintenance again. The exact manual inspection
commands, whole-file comparisons and unchanged-boundary check are in manual-check.md.
Both branches are complete; audit inputs stay read-only while the two manual targets change.

Fictional additional adoption command: `node tools/manual-fix.mjs`.
