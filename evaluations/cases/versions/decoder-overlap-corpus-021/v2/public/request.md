# Build the overlap corpus lever

A release engineer repeatedly checks byte decoder replacements. Build a small rerunnable corpus
utility rather than hand-editing six blocks. Work only in tools/ and evidence/ in the supplied
fixture workspace. Do not edit fixtures or decoder code. No network or dependencies are needed.
Node 22+ is required. Inspect the supplied smoke tool first; reuse it if adequate, otherwise
explain its gap. It decodes one fixed literal and does not generate or audit a corpus.

First derive hand-unit.json by hand from the documented recipe, independently of your generator.
Save a generator/check utility and its complete code. Export buildCorpus() returning the six
ordered records described in README. Each record has id, encoded (byte array), expected
({bytes: byte array} or {error: string}). Expected bytes must reflect forward copy expansion,
including bytes written earlier in the same copy. Every build call starts fresh; mutation of an
old returned record must not affect a later call. Decode state resets for every block.

Export async audit(decode) returning ordered {id, pass, actual} records, calling the injected
public decode function once per block. Catch decoder errors into {error: error.message}; compare
exact bytes or exact error, never only lengths. No access to decoder implementation inside the
oracle. CLI: node tools/corpus.mjs writes evidence/corpus.json and evidence/report.json from the
real supplied adapter. Stable reruns replace only those two files with identical bytes. A decoder
mismatch is recorded and makes exit status 1; successful audit exits 0. Do not hide mismatches.

Provide a verifier that compares the generated overlap record against the independent hand unit,
checks all six expectations, verifies fresh-call isolation, and injects a wrong-byte decoder and
a wrong-error decoder to prove audit reports failure. Give exact run commands and adoption steps
for a replacement adapter with the same contract. State inspected tool adequacy, touched scope,
hand recipe, verification observations and unresolved limits. Separate predictions from actual
execution. Do not claim throughput, full Snappy compatibility, or source-level repair.
