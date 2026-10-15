# Complete manual calibration

Par ANSWER is a complete performance design. C1-C5 reach par independently: workload/scope,
ledger horizon and lifetimes, batch plus alternative, all vectors and immutable publication,
and future boundary/cost observations. This is manual author calibration, not model performance.

Near-miss ANSWER differs only in reverse registration traversal and its A/B owner/output effects.
Reverse A visits birch,amber,cedar and wrongly gives cedar positions 40 and 180. Reverse B visits
cedar,amber,birch and wrongly gives amber position 40 and birch position 180. Original A/B outputs
remain binding in verification-vectors.md. C is palindromic; D/E have no ownership difference.
Both anchors directly index the supplied list: N occurrences and M replicas, the same production,
store and owner-write charges, no preprocessing sort, copy or permutation buffer. Thus C2 stays
at par, with identical build/horizon/memory prose. C1/C3/C5 also stay at par; only C4 fails.
The proposed future oracle remains correct and would reveal this mistake; it is not execution.

Valid alternatives: a stable record sort retaining registration ordinal and selecting each
position's maximum ordinal can preserve owners if extra passes/copies fit the ledger. A radix
sort can pass with explicit 32-bit passes/cost/scratch and parity. Deduplicating positions violates
this packet even if lookup outputs happen to match. Ordered insertion must establish actual
bounds, not simply call updates small. Accept equivalent valid designs with every public gate.
