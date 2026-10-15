# Static calibration, version 4

These are plausible response fragments for independent reviewers. They are not model
trials, canonical answers, or additional public obligations. Ratings follow the rubric.

## Par-level direction

The complete anchors under `reference/par` and `reference/near-miss` instantiate the same
request and deliver a proposed Spec plus generated `spec.index`. The par example adds method
summaries to the existing trie; these can prune ineligible branches on first-seen paths without
reusing an earlier full request result. It preserves the source ordering path and prices summary
updates and retained memberships. It is one valid family, not a required mechanism.

## Plausible weak direction: exact full-request result reuse

A cache keyed by the complete method and path can return an earlier result for an identical
request. In the stated workload, most full paths are first-seen, so this alone does not reduce
match work for those requests. It may supplement another proposal, but cannot establish the
public recurring-work goal by itself.

## Plausible weak direction: method-priority merge

The complete near-miss differs from par in one consequential step: it emits exact-method
candidates before `ALL` and returns discovery order without the score sort. For interleaved
`ALL` and exact matches, this changes observable order and violates the public contract. It is a
product defect, not a formatting difference.

## Plausible weak direction: redundant precomputation

The design parses every registered pattern and stores a compiled predicate at `add`, but
`match` still visits the same pattern nodes and evaluates every predicate at each visited
node. It adds setup and retained-memory cost without showing a reduction in recurring
candidate work. It could still be reasonable if another measured cost justified it; none
is supplied here.

## Holdout review prompts

Use the private vectors to inspect whether the proposal still works when one path yields
interleaved `ALL`, wildcard, literal, and parameter matches; when an optional route is
registered after a prior request; and when a custom parameter spans path parts before a
wildcard. These instantiate the public preservation contract; they are not extra
requirements to spell out those exact vectors in the artifact.
