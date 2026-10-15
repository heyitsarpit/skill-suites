# Complete fictional method output

This calibration is fictional, not an observed candidate run. The method sequence and outcomes
below are hypothetical. Actual authoring used static source, syntax and identity guards only.

The existing list.mjs prints three names. It cannot report missing exports, stale names, kind
mismatches or deprecation destinations. inventory.mjs already supplies the data boundary; I reused
it and added only audit.mjs and verify.mjs. No parser or release framework is necessary.

First I read alpha/package.json by hand: serve matches; upgrade points at core; socket is absent;
retired has no new counterpart. Sorting gives missing:socket, stale:retired, target:upgrade.
I saved hand-alpha.json before writing audit. I separately hand-derived expected.json: beta is
clean; gamma needs both kind:connect and target:connect. The utility does not overwrite either
oracle. Complete code and both oracle files are in artifacts/.

Materialize the saved artifacts in a fresh workspace. Set the source to this complete answer's
artifacts directory and the target to your copied public fixture directory:
```sh
artifact_source="/absolute/path/to/answer/artifacts"
fixture_target="/absolute/path/to/fresh/public/fixture"
cp -R "$artifact_source/tools" "$fixture_target/tools"
cp -R "$artifact_source/evidence" "$fixture_target/evidence"
cd "$fixture_target"
node list.mjs
node tools/audit.mjs
node tools/verify.mjs
node tools/audit.mjs
node tools/verify.mjs
```
Fictional outcome: list prints alpha,beta,gamma on separate lines. Both audit commands exit 1
because the fixture deliberately contains gaps. Both verifier commands exit 0 with their PASS
line. report.json bytes are identical across reruns. Fixture and hand-oracle bytes remain unchanged.
These are invented calibration observations, not authoring execution receipts or measured savings.

For future actual evidence, record each exit and report hash; compare before/after fixture and
oracle hashes. The verifier covers independent first-unit parity, the whole report, clean data,
missing whole map, two simultaneous defects on one name, unchanged inputs and retained exports.
Retain the utility beside the release checklist. For adoption on a later inventory, pass its data
to audit(input), independently check its first unit, and run the same verifier with separately
updated hand oracles in an authorized change. CLI reads the supplied inventory module and writes
only evidence/report.json; running from the fixture root is part of the contract. No persistent
state or manifest mutation occurs. An issue remains visible and cannot produce a success exit.

Versions differ legitimately; the audit does not bump core or adapters. First publish is still a
manual maintainer action outside this read-only task. This lever proves only supplied inventory
rules, not implementation equivalence, peer compatibility, npm readiness or arbitrary source
export discovery. Performance and root-cause repair are N/A; work reduction is rerunnable bounded
analysis, with no measured speed claim. Actual adoption and runtime checks remain future work.
