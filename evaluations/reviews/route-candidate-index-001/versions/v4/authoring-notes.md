# Authoring notes, route-candidate-index-001 v4

## Change reason

V3 asked for varied paths and methods but did not explain why a new path should
still benefit from less recurring match work. Its private criterion rejected a
complete-query result cache, although the public workload left repeated exact
queries open. The two pilot arms also included old examples, so the comparison
does not support a valid uplift claim. V3 bytes and scores remain untouched.

V4 adds one explicit workload assumption: a large route table receives requests
with high-cardinality path parameters, so most full paths are first-seen. Requests
still vary by HTTP method and include misses and cross-method overlap. This is a
proposed scenario, not a measured production profile. The quality criterion now
requires recurring work reduction for this scenario. Exact full-request result
reuse alone is below par, while it remains a possible supplement.

## Source and scope

- Hono source remains commit `588ec13fa68ea44fed1b5e1b503341db2bf09d70`.
- Pinned source copies and behavior context are cloned unchanged from v3.
- The output, router contract, and no-implementation boundary are unchanged.
- The complete par remains one valid design family, not a required answer recipe.
- The near-miss still differs in result ordering for interleaved `ALL` and exact
  matches; the workload and other requirements match the par.

## Review intent

Check that the scenario is realistic and clearly marked as an assumption, that
first-seen paths make the objective discriminative, and that the private rubric
does not impose a particular design family. Verify both complete anchors against
the updated request, inspect the single intended near-miss defect, and confirm
that public text exposes no answer recipe.
