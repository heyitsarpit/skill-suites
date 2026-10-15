# Fictional complete method output

This is a fictional calibration record, not observed candidate work. Inspection, hand derivation,
saving and successful commands below are hypothetical. Actual dataset authoring only checked
syntax, source identity and packet integrity. Future actual execution remains required.

The supplied smoke tool handles one literal; it has no generator, oracle or failure ledger.
I retained adapter.mjs as the decoder boundary and built the smaller missing corpus utility.
The hand unit starts AB; reading two bytes back successively gives ABABABAB. I saved that exact
unit independently before constructing the generator. The saved expected.json is a hand-derived
six-unit oracle, not copied from decoder output. All complete code is in artifacts/tools/.

Materialize artifacts/tools and artifacts/evidence in the public fixture workspace. Then run:
```sh
node smoke.mjs
node tools/corpus.mjs
node tools/verify.mjs
node tools/corpus.mjs
node tools/verify.mjs
```
Fictional observations: smoke prints [42]; audits report six passes; verifier prints its success
line both times; corpus.json and report.json bytes match across CLI reruns. The verifier checks
hand parity, every error class, exact bytes, fresh-call ownership, and two injected mismatches.
A wrong decoded byte with the correct length is rejected. A wrong error label is rejected.

For actual adoption, retain these commands in the release checklist and change the adapter import
to a replacement decode(bytes) implementation in a separate authorized change. Audit accepts
an injected function for in-process use. Each call resets block-local output; each build resets
corpus-local state. No global state survives a run. The CLI writes only the two named evidence
files and uses status 1 on any mismatch. It never patches the decoder or blesses faulty output.
Hand-unit.json and expected.json remain independent inputs and are never overwritten.

Scope is tools/ and evidence/ only. This proves the bounded recipes, not arbitrary format safety,
full Snappy compatibility or measured speed. No performance claim is made. Root-cause repair is
N/A: this task makes release checks repeatable. Work reduction is the repeatable one-pass recipe;
no runtime savings are measured. Actual command outcomes and byte hashes must be recorded later.
