# Provenance and adaptation

S1: github.com/golang/snappy, revision 9ae09f520e93143c782aa6088d18a5e300c69dd0.
Source facts: Decode length-header validation, destination len reuse, non-overlap precondition and
block format. Portable payload source supplies worked tag examples and forward repeat semantics.
Adaptation: fictional archive importer and supplied-block fetcher substitution; consumer test
scope and hypothetical bulk-copy regression are authored, not upstream bug claims.
Production files are redistributed unchanged with original per-file copyright comments and full
BSD-3-Clause LICENSE in public/snappy. decode.go copyright is 2011, not 2016; other files retain
their own dates. No fixture implements Decode or an oracle owner. Public files expose production
inputs and contract only; private answers, expected matrix, rubric and calibration stay private.
Static source inspection and hash/syntax/inventory checks are asserted evidence. Go runs, mutation
runs, repair runs and model trials are absent. No new guarantee is inferred from an unrun test.
