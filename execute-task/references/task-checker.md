# Check Task acceptance

1. Read the Task, relevant guarantees, candidate snapshot, reproduction/design findings, and
   evidence.
2. Check each acceptance claim against actual behavior. Reuse valid evidence; run missing checks.
   Use [runtime-verification](../../runtime-verification/SKILL.md) for runtime claims and
   [testing-policy](../../testing-policy/SKILL.md) for public-boundary checks.
3. Return PASS, ISSUES, or BLOCKED per claim with snapshot, conditions, evidence, and missing gates.
