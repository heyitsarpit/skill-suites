# Independent review: generation-cache-recency-cost-099 v2

Verdict: **PASS** for one bounded 8-minute static Luna xhigh pair. No packet blocker found.
The versioned v2 snapshot already supplies the packet hash inventory; no duplicate snapshot
was needed. Snapshot SHA-256:
`24f43b58316462f1f1e4ffb2bb898fb1ce4c9589789d1d5bbe2a9ebe806e3885`.

Case path citations below use packet root
`skills/evaluations/cases/versions/generation-cache-recency-cost-099`.

The v2 case aggregate is
`110573248db900515fdb70e92abd68fc6315a5970bd70e7994d4c11812431291`. All 15 packet files
match that snapshot's inventory and hashes. The public request is byte-identical to both complete
anchor requests. The exact QuickLRU excerpt ranges, extracted-source digest, upstream source and
MIT license hashes, and public notice match their pins. V1's 14-file snapshot, aggregate, freeze,
and final-review bindings also match; this review does not edit or supersede that frozen version.

The request is a feasible leaf assignment: write a maximum-450-word static decision memo from a
6.1 KB task and 3.5 KB excerpt, without execution. See
`v2/public/request.md:3-5,98-111`.
It asks for source analysis, one work comparison, a memory consequence, and a recommendation.
A full traffic ledger is optional; see v2 request lines 64-69, 100-107, and rubric lines 13-33.
This makes an eight-minute window plausible, not measured. It tests one work-reduction leaf, not
the full composite skill or causal uplift; one pair remains diagnostic under the lane protocol
(`evaluation-audits/2026-10-15-quality/parallel-lane-protocol.md:62-64,70-87`).

The public packet supplies contract, traffic, credits, fixture, and proxy as synthetic facts, and
clearly separates them from the pinned source. See v2 request lines 7-29, 35-50, 52-69, and 71-96.
It does not disclose a solution or require the anchor's recommendation. Alternative designs are
expressly accepted when they satisfy CA-17 and account for changed work (v2 request lines
100-107; v2 rubric lines 3-4, 28-33). Each rubric duty is public: source/contract, a relevant
comparison, a proxy consequence, authority, and evidence boundaries (v2 rubric lines 6-39).

The arithmetic is consistent under the stated proxy. Lookup subtotals are S 5,250 and QuickLRU
3,850 credits. Optional totals are 5,471 and 4,444. Steady QuickLRU proxy is 656 B: 320 B of
tables plus seven 48 B records. The stipulated resize proxy is 880 B: 320 B old tables, 192 B
replacement tables, six physical records (288 B), and ten array references (80 B). The six records
include distinct B-old and B-new records; array references point to those records and add reference
bytes only. The proxy's 880 B is not a source-derived live-heap peak or engine measurement; public
inputs explicitly label it fictional and leave actual allocation/reclamation unknown (request
lines 79-96; `v2/private/calibration.md:14-46`). No shared value is double-counted.

The par and near-miss requests are complete and identical to the public request. Their sole answer
difference is consequential: par reserves budget/contract approval to Nia Chen; the near miss lets
a performance reviewer approve while Nia reviews. See
`v2/private/reference/par/ANSWER.md:35`
and
`v2/private/reference/near-miss/ANSWER.md:35`.
That near miss contradicts the public authority clause (v2 request lines 20-21) and R4.

One nonblocking calibration limit: both anchors say enumeration yields current entries first
(see `v2/private/reference/par/ANSWER.md:10-13` and
`v2/private/reference/near-miss/ANSWER.md:10-13`). The supplied excerpt's
`entriesAscending` implementation yields unshadowed old entries before current entries
(`v2/public/source-excerpt.md:65-86,166-174`). The pinned source's
default iterator is current-first, but its source lines 235-253 are outside the excerpt. Public
CA-17 and R1 require uniqueness and current-value precedence, not order (v2 request lines 14-17;
v2 rubric lines 8-11). Do not score candidates on order or require this extra anchor claim.

The earlier discrimination audit correctly called v1 arithmetic-heavy. V2 narrows the duty by
making the complete traffic total optional and requiring only one decision-relevant work comparison
and one memory consequence. The supplied synthetic traffic and cost model still make this an
arithmetic-dominant static test (`evaluation-audits/2026-10-15-quality/discrimination.md:23-34`).
Treat that as a trial limit, not a claim of broad skill effectiveness.

No candidate, model, test, source execution, workload, or benchmark was run. No freeze, registry
update, or promotion was performed.
