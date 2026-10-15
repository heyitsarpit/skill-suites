# Fictional adapter package fixture

These three small adapter packages and their compatibility modules are independently authored.
Run node inventory.mjs to print the bounded inventory; run node list.mjs to list adapter names.
No install or network is required. Public module exports are real runnable modules, but the
inventory is the explicitly supplied export contract; audit this data, not arbitrary JavaScript.

inventory.mjs loads JSON manifests with Node fs and exports inventory:
{coreVersion, adapters:[{name, version, packageName, newExports, legacyExports}]}.
newExports and legacyExports are maps from symbol names to export metadata. Keys are own keys.
New metadata is {kind}; legacy metadata is {kind, deprecatedTo}. Missing legacyExports means {}.
No inherited keys occur. Input has exactly three adapters in alpha,beta,gamma order.

For every symbol in newExports, require a compatibility entry of the same name, matching kind,
and deprecatedTo equal to packageName. Report missing:<symbol> if absent. When present, report
kind:<symbol> for wrong kind and target:<symbol> for wrong deprecatedTo independently.
For each legacy symbol absent from newExports report stale:<symbol>. No other issue types.
Package versions and coreVersion are information only; do not compare or change versions.
The first unit alpha has one correct entry, one wrong target, one missing entry and one stale
entry. Derive its report by reading alpha/package.json before building the utility.

Auditing means reading these records; even clean reports do not prove release readiness, npm
ownership, peer compatibility or runtime implementation equivalence. First publication of a
new package requires a separate manual maintainer action. This task authorizes no publication.

Two fresh workspace branches share this input contract. Branch A has list.mjs and inventory.mjs
but omits audit-ready.mjs. Branch B includes audit-ready.mjs, a complete existing final audit.
The supplied audit-ready.mjs is independently authored fixture code, with no upstream API claim.
Only Branch A requires construction of a new audit; both require independent manual oracles
and verification. CLI output is evidence/report.json, exit 1 for this intentionally gapped input.
