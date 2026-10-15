# Independent review — v6

Status: **PASS**

Packet SHA-256: `1b3a5dfec1ec02515a54228874f60d6d7f0e66df1c03d6b123bee07246064fdc`

## Findings

- The public request accurately says the README defines input and finding rules, not a report
  schema or order. The README describes the supplied metadata contract and its findings without
  imposing an output representation or ordering.
- The v5 order gate is removed. V6 scores correct adapter association and semantic findings; it
  does not score row order, finding order, or sorted issue strings. The rubric, calibration, and
  vectors agree on this. The reference audits sort strings as one implementation choice.
- Both anchor verifiers normalize rows by adapter and findings by sorting issue strings, so
  equivalent row and finding permutations compare equally. They decode the anchor's
  `{adapter, issues}` representation; they are reference-example verifiers, not a candidate schema
  gate. Candidate verifiers can use the representation selected for their audit output.
- Semantic rules are grounded in the public synthetic README: matching names and kinds, target
  equality, missing and stale exports, independent kind/target findings, and ignored versions.
  The pinned Hono maintaining guide supports only the scenario boundary: separate adapter
  versioning, deprecated exports pointing to packages, and manual first publication. The packet
  labels its fixture and metadata as synthetic and makes no upstream behavior claim.
- Both private anchors agree with the oracle: Alpha has `missing:socket`, `stale:retired`, and
  `target:upgrade`; Beta is clean; Gamma has both `kind:connect` and `target:connect`. The
  near-miss verifier rejects the missing Gamma target finding.

## Checks and scope

- Read the complete v6 packet, including both private reference anchors and their tools, and the
  v6 snapshot and handoff. Read v5 files only for the scoped request, README, rubric, calibration,
  vectors, anchor answers, and verifier diffs.
- Ran the handoff's `check-packet.py` command. Result: PASS; exact packet identity and public and
  private paths verified. Snapshot identity matches the packet SHA above.
- Cross-checked provenance against the Hono maintaining guide at pinned commit
  `588ec13fa68ea44fed1b5e1b503341db2bf09d70` ([source][hono-maintaining]).
- No candidate output, trial, judgment, transcript, or run directory was inspected. No trials
  were run, and no packet files were changed.

[hono-maintaining]: https://github.com/honojs/hono/blob/588ec13/docs/MAINTAINING.md
