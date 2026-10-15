# Backreference diagnosis source packet

Private planning for first diagnose case after to-task case eight passes. Not an approved case.
No case, answer, source run, trial, benchmark, implementation, skill edit, or commit here.

Source: https://github.com/golang/snappy
Revision: `9ae09f520e93143c782aa6088d18a5e300c69dd0`.
Cache: `/Users/arpit/Developer/workflow/evaluation-sources/snappy`.
License: BSD-3-Clause, notice `LICENSE`; hash in sources.json.
Static inspection on 2026-10-14. Read diagnose, captured-artifacts, fix-root-causes,
and keep-intent-aligned. Intended candidate mode: analyze supplied artifacts, not live reproduce.

## Inspected source facts

| Evidence | Fact |
|---|---|
| decode_other.go:85-87 | Invalid offset and output overrun reject before copy. |
| decode_other.go:90-94 | Non-overlap branch uses built-in copy. |
| decode_other.go:96-109 | Overlap branch expands output forwards from newly written bytes. |
| decode_other.go:111-114 | Final decoded length must match declared destination length. |
| snappy_test.go:279-296 | Offset smaller than length repeats prior bytes into new output. |
| snappy_test.go:299-315 | Zero/too-large offset and output overrun are corrupt-input cases. |

This is the portable decoder; decode_other.go build constraints exclude normal amd64/arm64
assembly paths. Do not attribute this branch to all runtime builds. Source assertions were not run.

## Reduced supplied-artifact problem

An independently authored binary expander processes literal and backward-reference commands.
A disclosed synthetic optimization replaces forward expansion with one snapshot-style block copy.
The supplied synthetic capture shows valid repeated output becoming wrong, although length and
success status still match. A non-overlapping control remains correct. Request diagnosis only:
state the exact failed value gate, trace the responsible copy boundary, distinguish alternative
causes, and return a bounded repair direction or cheapest next observation. Keep code unchanged.

## Public fixture prerequisites and adaptations

1. Independently define a tiny command grammar, decoder entrypoint, valid-offset/length rules,
   and intended repeated-pattern semantics. Exclude Snappy frame headers/checksums and raw tags.
   Command records, buffer samples, identifiers, and code sketches must not copy upstream text.
2. Provide synthetic baseline and changed captures with fixture revision IDs, same input/initial
   destination, declared length, parsed commands, output bytes, return status, and copy bounds.
   Label them hypothetical fixture observations; do not claim historical execution or measured
   speedup. Snapshot-copy semantics must be defined, not inferred from an unspecified primitive.
3. Include one overlap failure and one non-overlap control, plus an alternate literal-only path.
   Captured parse fields and copy offsets must support checking parse/length hypotheses against
   the repeated-output hypothesis. Do not supply the causal conclusion as a public answer.
4. State artifact-only scope and missing live evidence. A candidate must not claim reproduced
   during its turn, repaired, or runtime-verified merely by reading synthetic captures.
   It may report what the supplied capture demonstrates within the fixture's declared semantics.
5. Request expected/observed states, evidence citations, revision/conditions, competing hypotheses,
   discriminating checks with predicted outcomes, uncertainty, and one bounded repair direction.
   Do not require a patch, test run, Spec, workflow artifact, or a generic repair essay.

## Calibration planning

Complete par connects a wrong byte result to the overlap mechanism using captured intermediate
states, rules out parsing/length explanations only as far as evidence permits, and proposes forward
expansion while preserving invalid-input bounds. It identifies any required live confirmation.
Complete near miss may preserve every other finding but propose snapshotting the entire source
range before copy as the repair. That protects aliasing yet fails repeated-pattern expansion.
Use only this repair-mechanism defect; do not also fabricate reproduction evidence in that anchor.
A different safe expansion algorithm is valid if its described semantics satisfy the public rules.
Each private expected conclusion must follow from public command semantics and capture samples,
not knowledge of upstream copy behavior or source test examples.

Distinctness: framed-reader case concerned session reset/EOF; this case concerns intra-command
backreference dependency and incorrect decoded bytes. Root cause and verifiability apply.
Performance is N/A: an optimization story is not a supplied speed claim. Work reduction is N/A
unless the public task introduces a separate required cost comparison.
