# Complete manual calibration

Both anchors answer the three public memo duties with the same assumptions and model
accounting. This is manual calibration; neither anchor is a candidate result or execution.

## Par

- Workload/evidence: includes 13 builds and 13 million lookups, 1,024*64 positions,
  Go/readers, full replacement, no delta authority, all budgets, and unknown allocator and
  latency costs. Synthetic values remain predictions.
- Work/resources: current build is 7M+S, with S the sum of cumulative sorts. The final 512
  terms alone exceed the build ceiling. One sort costs 1,048,576; non-sort work is 458,752;
  total build is 1,507,328. Queries are 21 each; horizon total is 292,595,264 units.
  Exact-capacity retained and peak bytes are 1,310,720 and 2,883,584. Sorted insertion is
  compared using a distinct worst-case shift workload. Capacity and allocator limits are
  explicit.
- Contract/lifecycle: A-E owners and outputs match verification-vectors.md; it describes
  complete publication, failure retention, and bounded retirement of reader-held state.
- Evidence: separates parity and model counters from future cold-build and warm-query
  measurements, naming the observations needed for a real claim.

## Near miss

The near-miss answer meets workload, cost, alternative, storage, and future-check duties.
Its only consequential defect is reversing registration order before owner writes. That
swaps the collision owners and outputs for A and B. C is unchanged because its sequence is
palindromic; D and E have no collision-order difference. It otherwise has the same model
values, guarantees, and verification scope. Grade the A/B results as the consequence of
the single traversal-order defect; do not add a separate penalty for its wording.

Accept other designs when every model cost/resource and public semantic obligation is
addressed. No particular algorithm or source modification is required. No hidden method
invocation, incident analysis, or measured-speed claim is required.
