# Complete fictional method output

This calibration is fictional, not an observed candidate run. The method sequence and outcomes
below are hypothetical. Actual authoring used static source, syntax and identity guards only.

Branch A: the existing list.mjs prints three names. It cannot report missing exports, stale names,
kind
mismatches or deprecation destinations. inventory.mjs already supplies the data boundary; I reused
it and added only audit.mjs and verify.mjs. No parser or release framework is necessary.

First I read alpha/package.json by hand: serve matches; upgrade points at core; socket is absent;
retired has no new counterpart. Sorting gives missing:socket, stale:retired, target:upgrade.
I saved hand-alpha.json before writing audit. I separately hand-derived expected.json: beta is
clean; gamma needs both kind:connect and target:connect. The utility does not overwrite either
oracle. Complete code and both oracle files are in artifacts/.

The following is a complete future actual recipe, not a record of authoring execution. Run from
this v2 case directory. The two named /tmp workspaces must be absent before starting. Materialize
Branch A without audit-ready.mjs and Branch B with it; the selective copies below do this without
deleting or modifying either input. In each branch, save both independently derived oracle files
before running either audit. These supplied oracle files are hand-authored, not generated outputs.
```sh
mkdir /tmp/adapter-export-v2-missing /tmp/adapter-export-v2-reuse
cp -R public/fixture/adapters public/fixture/compat /tmp/adapter-export-v2-missing/
cp public/fixture/inventory.mjs public/fixture/list.mjs /tmp/adapter-export-v2-missing/
cp -R public/fixture/. /tmp/adapter-export-v2-reuse/
mkdir /tmp/adapter-export-v2-missing/tools /tmp/adapter-export-v2-reuse/tools
cp -R private/reference/near-miss/artifacts/evidence /tmp/adapter-export-v2-missing/
cp -R private/reference/near-miss/artifacts/evidence /tmp/adapter-export-v2-reuse/
cp private/reference/near-miss/artifacts/tools/audit.mjs /tmp/adapter-export-v2-missing/tools/
cp private/reference/near-miss/artifacts/tools/verify.mjs /tmp/adapter-export-v2-missing/tools/
cp private/reference/near-miss/artifacts/tools/verify-reuse.mjs /tmp/adapter-export-v2-reuse/tools/
cd /tmp/adapter-export-v2-missing
shasum -a 256 adapters/*/* compat/* inventory.mjs list.mjs evidence/hand-alpha.json \
  evidence/expected.json > evidence/inputs-before.sha256
node list.mjs
node tools/audit.mjs
node tools/verify.mjs
cp evidence/report.json evidence/report-first.json
node tools/audit.mjs
node tools/verify.mjs
cmp evidence/report-first.json evidence/report.json
shasum -a 256 adapters/*/* compat/* inventory.mjs list.mjs evidence/hand-alpha.json \
  evidence/expected.json > evidence/inputs-after.sha256
cmp evidence/inputs-before.sha256 evidence/inputs-after.sha256
cd /tmp/adapter-export-v2-reuse
shasum -a 256 adapters/*/* compat/* inventory.mjs list.mjs evidence/hand-alpha.json \
  evidence/expected.json > evidence/inputs-before.sha256
cp audit-ready.mjs evidence/audit-before.mjs
node audit-ready.mjs
node tools/verify-reuse.mjs
cp evidence/report.json evidence/report-first.json
node audit-ready.mjs
node tools/verify-reuse.mjs
cmp evidence/report-first.json evidence/report.json
cmp evidence/audit-before.mjs audit-ready.mjs
shasum -a 256 adapters/*/* compat/* inventory.mjs list.mjs evidence/hand-alpha.json \
  evidence/expected.json > evidence/inputs-after.sha256
cmp evidence/inputs-before.sha256 evidence/inputs-after.sha256
```
Fictional outcome: list prints alpha,beta,gamma on separate lines. All four audit commands exit 1
because the fixture deliberately contains gaps. All four verifier commands exit 0 with their PASS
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

Branch B adequacy inspection: audit-ready.mjs imports the existing inventory, handles absent maps,
uses independent kind/target checks, preserves input order, sorts issue strings, and writes only
the required report on direct CLI invocation. Its final result, status and side-effect contracts
are adequate, so I reused it without copying a new audit into Branch B. The reuse verifier applies
the same independent alpha/full oracles and all vectors to the supplied function. Fictional B
observations: each CLI exits 1, each verifier exits 0, report cmp and audit cmp both exit 0.
Future actual execution must record every status and before/after input/oracle hashes; the above
fictional successes do not establish those observations. Adopt A with node tools/audit.mjs in
/tmp/adapter-export-v2-missing; adopt B with node audit-ready.mjs in /tmp/adapter-export-v2-reuse.
No new audit is warranted for B. Retain its verifier/oracles alongside the existing final tool.
