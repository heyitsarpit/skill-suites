# Manual correction and first-unit record

## First-unit derivation

Alpha declares open `Q1`, and its coverage references `Q1`. `spec.index` contains
`src/alpha/Alpha.spec` twice. The independent row is root ID `Alpha`, index count 2, local refs
`[Q1]`, issue `index-duplicate`.

## Branch B corrections

Read `manual/usage.md` first. Change its third line from `evidnce/` to `evidence/`. Then read
`manual/review.md` and change its third line from `replaces` to `supplements`. Each file has five
lines; the complete before/after appears in the two-hunk `manual.patch`.

Two evident corrections with no queued batch do not justify a fixer. Reconsider if a later request
covers more than five files or the same correction recurs twice. These thresholds guide judgment;
they are not measured savings.

From the workspace root, inspect both edits and the unchanged boundary:

```sh
diff -u public/fixture/manual/usage.md output/manual/usage.md
diff -u public/fixture/manual/review.md output/manual/review.md
cmp public/fixture/manual/README.md output/manual/README.md
cmp public/fixture/README.md output/README.md
cmp public/fixture/inventory.mjs output/inventory.mjs
cmp public/fixture/spec.index output/spec.index
diff -r public/fixture/src output/src
```

The two diffs show only the requested line changes. The four `cmp` commands and `diff -r` must
match. The patch must apply to a fresh fixture copy and reproduce both edited files. Branch A
hashes its inputs after these authorized manual edits and confirms that its audit leaves them
unchanged.
