# Bounded fact contract

This fixture and its inventory helper are independently authored, public and runnable.
Supported Spec subset: root spec ID, metadata status/basis/location, requirements section with
R declarations, open section with Q declarations, coverage section with @R row headers and
open_by [@Q1, @Q2] fields, tests section. Four-space indentation, no prose references, no groups,
no continuation fields, no nested sections. The audit only extracts root spec ID, open Q IDs and
coverage open_by Q references; it does not parse or validate other sections.
Index is one relative .spec path per nonempty LF line. Duplicate entries remain countable.
Discover every .spec file recursively under src/, including omitted entries. Index-only paths get
specId null and localRefs []. Existing files retain their own specId and coverage-order Q refs.

## Report shape

The report is a JSON array of rows. Each row has exactly these fields: `path` (slash-separated
path relative to the fixture root), `indexCount` (integer), `specId` (string or null), `localRefs`
(array of Q IDs in coverage order, including repetitions), and `issues` (array of strings). Sort
rows by ascending `path`. Object property order is not significant. Put the applicable index issue
first, followed by distinct `local-unresolved:Qn` issues in first-occurrence order.

## Issue rules

- Each discovered file has exactly one index entry: count 0 yields `index-missing`; count >1
  yields `index-duplicate`. An index-only path yields `index-target-missing`; do not add
  `index-duplicate` there.
- Each coverage `open_by` occurrence resolves only against that file's open Q declarations.
  Each missing ID yields `local-unresolved:Qn`. Repeated occurrences yield one issue but stay in
  `localRefs`.
- These checks are independent; index defects must not hide local-reference defects.

## Reference vectors

- V1 original: Alpha has count 2, refs [Q1], index-duplicate. Beta has count 1, refs
  [Q1,Q2,Q2] and local-unresolved:Q2. Gamma has count 0, refs [Q2], index-missing. Ghost is
  index-only.
- V2 index without duplicate Alpha plus appended Gamma: Alpha/Gamma clean; Beta/Ghost unchanged.
- V3 Beta coverage references Q3 instead of every Q2: local-unresolved:Q3, even though Gamma
  has an open Q3. This requires file-local resolution.
- V4 empty index: Alpha/Beta/Gamma each index-missing; Beta also local-unresolved:Q2; no Ghost
  row.
- V5 add Beta open Q2 in the open section only: Beta issues []; all other rows unchanged.
- V6 repeat original CLI: identical bytes, exit 1 each time; clean V2 plus V5 minus Ghost exits 0.
  An unexpected absent root exits 2 and produces no report.

The required eight-minute verifier set is the full V1 report and hand row, V3, V4, a clean input,
and unchanged fixture inputs. V2, V5, V6, rerun-byte identity and absent-root behavior are optional
diagnostics outside that timed set.

The helper `inventory.mjs` is an index listing, not a quality or readiness checker. General
workflow check diagnoses wider syntax/graph/index obligations; exact report rows and the bounded
vector comparisons are additional evidence, not a replacement.
