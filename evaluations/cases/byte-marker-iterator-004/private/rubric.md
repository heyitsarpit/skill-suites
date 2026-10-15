# Private rubric, version 1

Score all criteria below/par/above/inconclusive against the public packet and complete artifacts.
Require at least par on every criterion. Any below requires revision; do not average failures.
Missing inspectable design evidence is inconclusive. Above needs a stronger justified design/check.
Grammar readiness is separate. Accept sound unlisted shapes that retain all public obligations.

1. Byte fidelity: absolute offsets, greedy leftmost full matches, non-overlap, arbitrary bytes.
2. Progress and exhaustion: empty marker includes N once; no overflow; permanent O(1) None.
3. Borrowing and closure: encoded slice lifetimes, exclusive next, independent state, no copying.
4. Resource reasoning: O(1) setup/owned space, lazy work, honest full-consumption bound.
5. Falsifiable evidence: complete sequences, independent oracle, boundaries, borrow and work checks.

For fidelity, require all fixture sequences, not only first matches. Overlap may not reappear after
advancing one byte. Marker length beyond record yields nothing; no Unicode-boundary substitutions.
For progress, require a representation that avoids sentinel N+1 arithmetic at the final empty match.
A miss exhausts immediately. Subsequent None calls perform no comparisons, not repeated rescans.
For closure, require usable Rust types/usage, retained immutable slice borrows and iterator state
ownership. Borrow safety needs type-level enforcement; immutable prose alone is insufficient.
For resources, qualify naive byte comparison as at most O((N+1)*(M+1)), not automatically linear.
Include candidate/byte/output work and distinguish borrowed bytes from iterator-owned storage.
Full output materialization or marker-prefix allocation violates the no-heap contract.
For evidence, require concrete expected sequences, independent cursor/early-stop observations,
compile-time borrow checks, adversarial repeated prefixes and counters for exhausted calls.
Planned checks and static grammar validity prove no behavior, measured speed or runtime allocation.
Observed method adherence is separate and requires evidence against assigned skill bytes.
No skill names, role claims, upstream algorithms or exact private template are mandatory.
