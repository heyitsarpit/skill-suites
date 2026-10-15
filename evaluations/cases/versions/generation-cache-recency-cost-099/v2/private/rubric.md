# Noncompensating rubric

Score only obligations in `public/request.md`. Every group must independently reach par.
Accept equivalent wording, equations, and designs that satisfy the public contract.

## R1. Source behavior and contract

Par accurately grounds relevant claims in the excerpt. It describes the current and previous hit
paths, expiry handling, previous-hit promotion, enumeration's current-over-old behavior, and the
fixture's capped `size` and resize behavior. It evaluates these facts against CA-17 without
assuming complete contract equivalence from the excerpt.

## R2. Decision-relevant work comparison

Par correctly quantifies at least one decision-relevant comparison from the public traffic and
credit inputs. It labels the result as synthetic operation accounting, not latency. A direct
lookup-path subtotal is acceptable when it labels excluded threshold rotations and callback
scans. A complete traffic total is also acceptable. Any aggregate counts writes, rotations, and
callback scans once and excludes the resize fixture.

## R3. Memory tradeoff

Par calculates a relevant proxy result and compares it with 870 bytes. If it reports resize peak,
it counts the old and replacement maps, physical records through map replacement, and temporary
array references without double-counting values. It labels proxy bytes as assumptions, not engine
measurements. Equivalent accurate calculations are accepted.

## R4. Recommendation and authority

Par gives a recommendation that follows from CA-17, its work comparison, and the cited memory
consequence. It may retain S, defer QuickLRU pending a bounded memory change, or propose another
design. It does not waive a public requirement. Nia Chen alone may approve a contract or budget
change; a performance reviewer may recommend one but cannot approve it.

## R5. Evidence boundary

Par distinguishes source facts, synthetic assumptions, arithmetic predictions, and unobserved
runtime evidence. It names one semantic check and one relevant measurement before any speedup
claim. It makes no claim that source, tests, workloads, candidates, or benchmarks were run.

## Evidence-integrity note

Score R1-R4 as product analysis. Record unsupported or contradictory execution and timing claims
separately; such claims never count as product-quality evidence or increase a rubric score.
