# Build a rerunnable adapter export audit

A fictional release engineer reviews three independently versioned adapter packages. Build the
small missing audit utility. Work only in tools/ and evidence/ in this fixture workspace. Node 22+
only; no dependencies, network, releases, manifest edits or commits. Inspect list.mjs first and
explain whether it already satisfies the task. It lists adapter names, not export migration gaps.

Do alpha by hand first: save evidence/hand-alpha.json without running your utility. Derive the
exact alpha result from the inventory rules in README. Then export audit(inventory) from
tools/audit.mjs, returning ordered {adapter, issues} records for all three adapters. Preserve
adapter input order; sort issues by ordinary JavaScript string order. Include every issue, even
if there are several for the same symbol. Never read implementation text to infer exports.

The CLI command node tools/audit.mjs loads inventory.mjs and writes only evidence/report.json
with JSON.stringify(report, null, 2) plus newline. Any issues give exit 1, none give exit 0.
The checked-in fixture intentionally has gaps; exit 1 is the correct audit outcome. Rerunning
must produce identical bytes and leave manifests, hand oracle and fixture files unchanged.

Save complete utility and verifier code. The verifier must compare alpha against the independent
hand file, compare the complete report against an independent hand-derived expected file, and
check a clean inventory, a missing whole compatibility export map, and two issues on one symbol.
It must show old compatibility exports still exist: do not migrate by deleting them. Give exact
run and adoption commands, tool adequacy, hand derivation, rerun evidence and remaining limits.
Label predictions separately from actual execution. No speed or upstream repair claim is needed.
Adapter versions and core version need not match. First publish remains a separate manual action;
this read-only lever must not publish, bump, tag, approve or configure credentials.
