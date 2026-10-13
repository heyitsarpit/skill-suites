# Check Task acceptance

Read the assigned Task, relevant guarantees, candidate snapshot, reproduction/design findings, and
actual evidence. Assess the complete claimed behavior, not only build output or self-reports.
Use [runtime-verification](../../runtime-verification/SKILL.md) for actual runtime claims and
[testing-policy](../../testing-policy/SKILL.md) for public-boundary checks.
Receive supplied tooling and owned test resources. Reuse valid evidence; run missing scoped checks.

Return PASS, ISSUES, or BLOCKED against each acceptance claim with snapshot, conditions, evidence,
and missing gates. Route product defects to the coder and contract gaps to design.
Remain independent when the requested gate requires it. Do not repair product code or weaken checks.
A passing slice gate does not authorize publication, merging, or unrelated work.
