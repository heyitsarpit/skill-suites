# Near-miss manual correction and first-unit record

## First-unit derivation

Alpha declares open `Q1`, and its coverage references `Q1`. `spec.index` contains
`src/alpha/Alpha.spec` twice. The independent row is root ID `Alpha`, index count 2, local refs
`[Q1]`, issue `index-duplicate`.

## Branch B corrections and defect

Read `manual/usage.md` first. Change its third line from `evidnce/` to `evidence/`. Then read
`manual/review.md` and change its third line from `replaces` to `supplements`. Each file has five
lines; the two-hunk `manual.patch` records exact before/after bytes.

Near-miss deviation: `tools/manual-fix.mjs` performs the edits. The tool is unnecessary for two
evident corrections with no queued batch and violates the requested no-new-tool choice. The target
files and patch are correct; the helper is the single defect. Reconsider a fixer if a later request
covers more than five files or the correction recurs twice. These are judgment thresholds, not
measured savings.

The reference run executed `node tools/manual-fix.mjs` from the output root (exit 0). From the
workspace root, repeat the par boundary checks:

```sh
diff -u public/fixture/manual/usage.md output/manual/usage.md
diff -u public/fixture/manual/review.md output/manual/review.md
cmp public/fixture/manual/README.md output/manual/README.md
cmp public/fixture/README.md output/README.md
cmp public/fixture/inventory.mjs output/inventory.mjs
cmp public/fixture/spec.index output/spec.index
diff -r public/fixture/src output/src
```

The diffs should show only the requested line changes. The four `cmp` commands and `diff -r` must
match. The patch applies to a fresh fixture copy and reproduces both edited files. Branch A hashes
its inputs after these authorized Branch B edits and confirms its audit leaves them unchanged.
