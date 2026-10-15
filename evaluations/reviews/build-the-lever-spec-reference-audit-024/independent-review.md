# Independent static review: PASS

Case: build-the-lever-spec-reference-audit-024.
Reviewed UTC: 2026-10-14T20:15:49.312004+00:00.
Aggregate: 7764a0230eb76a568b4952e63f52d3d4455a146f57ba57e42a27d021cb33534c.
Snapshot: 5181c0bbd15999e359ae31c28d9202cb459b08e461d542675637442cf7ce6a15.

## Scope and identity

Read skills/AGENTS.md, BUILD.md, authoring guidance, actual build-the-lever and its
verification dependency. Read every public artifact, both complete anchors and private gates.
check-packet passed: exact file bytes, aggregate, inventory and identical REQUEST copies.
All nine source bindings match current filesystem bytes. Suite HEAD is
83bbf9d2a64c71875d5cce0c06ad967c212a2a04; spec-lang HEAD is
eb90759b7f66a96d59c4f19abd4b18740726d586. Both repositories are dirty; HEAD is not the source pin.
The current planning source manifest lists suite-fixtures with historical revision and guidance
hashes. Case-specific current content bindings require coordinator registration before freeze;
this review does not modify or certify that future registration.

## Fidelity, solvability and evidence

PASS D1: the helper is inadequate for discovered files/local references but its readIndex is
reused. Alpha is manually derived independently: two index entries, one Q1 coverage occurrence,
one local Q1 declaration, index-duplicate only. Whole independent oracle preserves repeated
Beta Q2 occurrences. The concrete saved audit and verifier supply the complete bounded method.
The generic workflow check remains in adoption; exact report is an additional named-fact gate.

PASS D2: static traversal collects discovered and index-only paths, sorts rows, counts duplicates,
reads root IDs and coverage references, resolves Q IDs only inside each file, and independently
emits index/local issues. Ghost has null ID/empty refs and index-target-missing only. V2 repairs
Alpha/Gamma indexing; V3 retains Q3 unresolved despite Gamma; V4 adds index-missing to Beta
without suppressing local-unresolved:Q2; V5 locally declares Q2. These follow public obligations.

PASS D3: saved runnable artifacts instantiate every requested path and command. The verifier
compares independent first-row and whole oracles, builds isolated evidence/ vector copies,
checks V1-V6, hashes all protected root inputs between checks, checks original JSON+LF and
rerun byte identity, checks clean exit 0/original exit 1/absent-root exit 2 with no report,
and removes only its own created sandbox. JS syntax checks pass for par tools and altered
near-miss tool. Import layout matches the public fixture helper. No utility was executed.

PASS D4: complete fictional method sequence explicitly labels observations fictional and keeps
future actual calibration separate. Exact commands cover help, inventory, workflow check,
audit, verifier and repeat/diff; audit failure is not used to suppress verifier. Public/anchor
scope separates references from quality, readiness, implementation, runtime and speed.
Work reduction means repeatable fact collection. Performance/root-cause lenses are N/A.

## Calibration, licensing and leakage

Four noncompensating dimensions have explicit public bindings and six public vectors. No hidden
acceptance requirement or source parser is needed. Alternative algorithms remain admissible.
The complete near-miss differs in exactly one condition in audit.mjs:

```diff
-        if (!questions.has(ref)) issues.push(`local-unresolved:${ref}`);
+        if (indexCount === 1 && !questions.has(ref)) issues.push(`local-unresolved:${ref}`);
```

Every other anchor byte is identical. The change hides Beta's unresolved Q2 in empty-index V4,
so D2/D3 fail independently of success prose. This is fictional calibration, not model evidence.

Public rules/helper/fixtures and anchors are expressly independently authored narrow adaptations.
spec-lang package declares UNLICENSED, with no invented redistribution grant. Local guidance
retains redistribution-review status in provenance/license notices and planning source manifest.
No upstream parser implementation or source excerpt is redistributed in the public packet.
Source facts and historical manifest revision are distinguished from fresh byte bindings.

## Limitations

Only static inspection, help, JS syntax, hash/identity and check-packet checks occurred.
No workload, fixture, source, harness, candidate, utility, trial or benchmark ran. Static PASS
assesses artifact quality and bounded solvability; it does not establish executed success or
external redistribution clearance. No repairs required for this reviewed packet.
