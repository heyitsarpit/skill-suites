# Independent review: route-candidate-index-001 v4

**PASS** for case aggregate
`4fdf28b3382a64c95a0ecd12c862ef448eab6617049348ca9de2231f750a7189`.

Reviewer: `/root/route_case_v4/route001_v4_review`  
Reviewed UTC: `2026-10-15T07:55:37Z`

The full review passed on the preceding snapshot. A focused final recheck confirmed
the T2 wording correction and packet identity for the aggregate above. The public
request and both anchor request copies are byte-identical. The par and near-miss
indexes match. Their only outcome difference is match ordering: the near-miss emits
exact-method candidates before `ALL` and omits the score sort.

The first-seen-path workload is an explicit proposed scenario, not a production
claim. It supports a recurring-work objective for new paths without naming a design
recipe. The calibration rejects full-request result reuse only as the sole rationale
for this workload, while allowing it as a supplement. Pinned Hono source copies
match the stated revision.

Both anchors pass `workflow index`, `workflow check`, and
`workflow format --check` in their exact output roots. Packet identity checks pass
for v4 and frozen v3. No v4 candidate trial, product evaluation, or benchmark ran.
