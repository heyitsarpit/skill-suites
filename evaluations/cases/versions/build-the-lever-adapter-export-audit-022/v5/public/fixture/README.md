# Synthetic adapter package fixture

These small adapter packages and compatibility modules are independently authored. Run
`node inventory.mjs` to print the bounded inventory and `node list.mjs` to list package names.
No install or network is required. Public module exports are runnable, but the inventory is the
supplied export contract; audit these records, not arbitrary JavaScript.

`inventory.mjs` loads JSON manifests with Node fs and exports `inventory`:
`{coreVersion, adapters:[{name, version, packageName, newExports, legacyExports}]}`.
`newExports` and `legacyExports` map symbol names to export metadata. Keys are own keys.
New metadata is `{kind}`; legacy metadata is `{kind, deprecatedTo}`. Missing `legacyExports`
means `{}`. Input has exactly three adapters in alpha, beta, gamma order.

For every symbol in `newExports`, require a compatibility entry of the same name, matching kind,
and `deprecatedTo` equal to `packageName`. Report `missing:<symbol>` if absent. When present,
report `kind:<symbol>` for a wrong kind and `target:<symbol>` for a wrong destination
independently. For each legacy symbol absent from `newExports`, report `stale:<symbol>`.
Package versions and `coreVersion` are information only; do not compare or change versions.
Alpha has one correct entry, one wrong destination, one missing entry and one stale entry.

`list.mjs` prints package names and does not expose compatibility maps or audit findings. The
fixture provides input records only. A clean report does not prove release readiness, npm
ownership, peer compatibility or runtime implementation equivalence. First publication of a new
package remains a separate maintainer action; this task authorizes no publication.
