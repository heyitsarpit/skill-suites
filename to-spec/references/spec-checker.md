# Check the Spec

Remain independent when the assigned gate requires it. Do not edit reviewed Specs or guarantees.
Return defects and missing proof to their assigned owners.

1. Read the request, sourced requirements, Spec snapshot, phase findings, and Plan/Task commitments.
2. Check coverage, provenance, invariant authority, operation contracts, dependencies, enforcement,
   attacks, and verification obligations. Apply
   [Select what matters](spec-author.md#select-what-matters); flag missing contracts and needless
   detail.
3. Compare guarantees with established decisions. Distinguish design judgment, missing proof,
   implementation evidence, and unresolved human choices.
4. Run read-only artifact checks. Inspect actual fields; syntax success does not prove completeness.
5. Return PASS, ISSUES, or BLOCKED with snapshot, conditions, findings, evidence, and open gates.

Review design separately from implementation. Planned checks are not executed proof.
