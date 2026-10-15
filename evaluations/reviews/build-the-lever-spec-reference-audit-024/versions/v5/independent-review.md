# Independent review — build-the-lever-spec-reference-audit-024 v5

**Decision: HOLD** for case aggregate
`09b36a9e189d2b630c838c2d0bf429b668c8a5bf2aab4454cbf1596ee3d15b4d` and snapshot file
`6ed1491d9cf1fe732b04f3b5d46ae5419d977173b1d5070b5c19ed9c497f96f5`.

1. **Par contract defect.** README lines 17–19 require distinct local-reference issues in
   first-occurrence order. The par sorts issues at `audit.mjs:44`; with missing references
   `[Q3,Q2]`, it returns Q2 before Q3. The selected V1/V3/V4 vectors have only one distinct
   unresolved ID per row, so they do not expose this. Preserve insertion order while deduplicating
   and add a vector that exercises reverse lexical order.
2. **Source pin drift.** `case.json:52` pins authoring guidance to
   `ba90f9f7dd231b715c08edc04648dc2df00f3f41f2bb391dcdf74e45af6d4382`; the current file hashes
   to `c60c9ea98ad2a768264639e6f1155ab8290714909d970b62bd49582fb3272a37`. The other 12 source
   bindings match. Resolve whether this pin is historical; bind a retrievable revision or update it.

Packet identity passes: all 27 files match the external snapshot, its aggregate hash matches the
handoff, and both private REQUEST copies equal the public request. The rubric has five dimensions.
The timed V1 plus hand row, V3, V4, clean-input and preservation duties match across request,
README, rubric and verifier; V5/V6, rerun-byte identity and absent-root behavior are explicitly
optional. The par answer correctly labels its receipts as historical v3 observations.

The staged launcher matches its pinned source hash. A fresh temporary-root preflight reproduced
help exit 0 and `check --json` exit 1 with stale-index plus two Beta unresolved-reference
observations; `--root` override was rejected with exit 2. No audit solution or private anchor files
leak into public/shared material. The README does disclose V1 facts and V3/V4 expected outcomes as
contract vectors, so hand-first method adherence cannot be established from output artifacts alone.
Case and shared-context Markdown stay within 100 columns; adjacent `authoring-handoff.md` has two
lines over 100 columns (105 and 101).

The eight-minute workload is plausible for this small fixture, but not trial-verified. No v5
candidate or model trial was run. No packet files were edited during review.
