# Provenance and adaptation

Source: https://github.com/golang/snappy
Pinned revision: `9ae09f520e93143c782aa6088d18a5e300c69dd0`. License: BSD-3-Clause. Full notices are
at `public/repository/LICENSE.txt` and `private/source-LICENSE.txt`.

The v2 independent review verified the pinned source hashes and the block Decode contract: exact
decoded output, nil destination support, prefix reuse when the destination is long enough,
allocation otherwise, and non-overlap between source and destination. Decode does not own stream
framing; Reader does. The product source and tests were not run.

The interface note and workflow records are synthetic. The fixture contains no product caller
source or test files. Package-level future commands are supplied in `public/repository/TOOLING.md`;
proposed test and evidence paths in the anchors are future work, not existing files. The Plan is the
authority for adapted outcomes and constraints. No claim about caller file ownership or resource
independence is made.

The v2 method pin for `skills/evaluations/docs/authoring.md` is retained as historical review-time
metadata only. Current authoring guidance is not a candidate method binding or a v3 freeze blocker.
Active method entrypoint pins are listed in `private/method-pins.json`.
