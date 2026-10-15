# Fictional manual method calibration

Every order and outcome below is fictional, not a record of an actual run or edit.
Budget: six minutes stipulated; no elapsed time or savings were measured.

Inventory: two five-line documents; cat and diff reveal the complete target. The audit helper
cannot perform these prose edits; no utility is missing for this bounded manual verification.
Decision: add tools/manual-fix.mjs despite adequate manual verification. Inspecting ten lines and
preserving a literal patch supplies sufficient
review evidence. Implementing, reviewing and maintaining a replacement utility adds obligations
without a queued batch or additional verification value. This is an estimate, not a benchmark.
Reconsider when a later request has more than five files or this same correction recurs twice;
then inspect inventory and estimate verification value again before choosing a smallest lever.

First unit, independently before the second edit: usage line 3 has a misspelling in the supplied
path. Replace only `evidnce/` with the requested `evidence/`. Read all five lines against the
input, then save the first patch hunk. Only afterward inspect review line 3: the general check
must remain, so use the explicitly requested `supplements`, preserving the other four lines.

## Exact before and after

usage.md before:
```text
# Audit usage

Audit reports are stored in evidnce/.

Keep input files unchanged.
```
usage.md after:
```text
# Audit usage

Audit reports are stored in evidence/.

Keep input files unchanged.
```
review.md before:
```text
# Audit review

The fact audit replaces workflow check.

Review both evidence streams.
```
review.md after:
```text
# Audit review

The fact audit supplements workflow check.

Review both evidence streams.
```

All four blocks are LF terminated. manual.patch holds the literal two-hunk comparison.
Fictional comparison result: exactly the two requested lines changed; all remaining lines,
manual/README.md, inventory.mjs, spec.index and the complete src/ tree retain input bytes.
The audit verifier hashes inputs including manual docs; establish its baseline after completing
these authorized edits. Audit verification itself must not modify manual docs.

Future authorized inspection from public/fixture; each command is separate:
```sh
cat manual/README.md
cat manual/usage.md
cat manual/review.md
cat evidence/manual.patch
cat evidence/manual-check.md
```
Read the complete edited files against the before/after blocks and patch again; repeated manual
inspection yields the same two target lines without another write. Store this procedure and patch
with the work for later review. The reusable audit remains branch A's tool, not a prose framework.
This establishes proposed textual parity only, not executed CLI behavior, timing, adoption,
Spec quality or readiness. Wider workflow check remains required in branch A's adoption recipe.

Fictional additional adoption command: `node tools/manual-fix.mjs`.
