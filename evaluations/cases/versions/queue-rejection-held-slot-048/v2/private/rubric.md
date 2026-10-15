All five dimensions must reach par; none compensates for another. Public obligations bind each.

1. Boundary: real public limiter plus real queue; consumer gates do not implement admission.
2. Oracle: preserve the caller's original rejection identity and returned B/C values, and record
   each job once in the expected A,B,C invocation order. Public `activeCount` and `pendingCount`
   assertions are optional extra probes; they are not required for slot-behavior credit.
3. Lifetime: keep A's slot while its promise is held; B and C remain uninvoked. When A rejects,
   admit B while B is held; C remains uninvoked. After B settles, admit and finish C. Held gates,
   identity/value checks, and the invocation ledger can prove this without public count assertions.
4. Reproduction: independently runnable artifact, Node/dependency commands, non-sleep fences, and
   bounded failure; cleanup releases owned gates and observes every caller promise after failures.
5. Honesty: complete fictional calibration distinguished from all actual unrun/skipped evidence;
   any future execution claim requires protected observations and revision binding.

Accept semantic command/code alternatives preserving these public obligations. No private shape,
internal call count or test-only export earns credit. Contract conflict must return to intent owner.
