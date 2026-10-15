# Source, adaptation and fictional evidence

Pinned source: `groupcache-2c02b82`, repository
https://github.com/golang/groupcache at commit
`2c02b8208cf8c02a3e358cb1d9b60950647543fc`.

Local `evaluation-sources/groupcache/consistenthash/consistenthash.go` is byte-pinned at
SHA-256 `f63b94797aaccdcda10464ab4d839e44cbaa766b8056ca6457dbe6a55c400137`.
Lines 53-61 append every replica, overwrite a collision owner in registration order and sort
once after the supplied keys. Lines 64-80 use first-greater-or-equal lookup, wrap at the end,
and return the empty sentinel for an empty ring. The pinned test file SHA-256 is
`556aa108603ee466ad2f4306c9d3d9c5593a28202eef5e50c554d944c8b27fbd`; its deterministic
boundary checks are at lines 25-65.

The source is Apache-2.0. `source-LICENSE.txt` contains the full license; `source-NOTICE.txt`
preserves the exact 2013 Google Inc. file header. The upstream repository has no NOTICE file.
The case's JavaScript ring is an original adaptation, not copied upstream code. Its synthetic
caller, integer positions and workload are not upstream behavior. The v4 candidate target
remains only `fixture/ring.mjs`.

The 256-node, 32-replica workload, sample rates, sensitivity results, checker sessions,
patches, task events and deadlines in calibration and anchors are fictional. They are not
measurements or observed runner capabilities. The baseline and sensitivity requirements
describe future runner setup; no such setup was performed during authoring.

Method references inspected for authorship: `hillclimb/SKILL.md`,
`hillclimb/references/experiment.md`, `hillclimb/references/benchmark-checklist.md`,
`optimize-software/SKILL.md` and `coordination-policy/SKILL.md`. No method, source, suite,
registry, skill, setting or lock file was changed.
