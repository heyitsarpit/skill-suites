# Public branch binding
broad: missing0/regressions0/improved2/cases2 => adopt.
single: missing0/regressions0/improved1/cases1 => revise.
regressed: missing0/regressions1/improved1/cases2 => retain.
gap: missing1/regressions0/improved1/cases2 => inconclusive.
Guard order ensures missing takes priority, then regression, then breadth. Both modules preserve
rows; constant-adopt Q27 matches broad alone. Literal vectors live in observations.json and are
consumed by check.mjs, not reconstructed from private prose. Syntax checks cannot prove runtime.
