# Rubric review: route-candidate-index-001

Verdict: ISSUES. Public task is solvable and useful. Clarify overall rejection before freezing.
Reviewer: independent evaluation-design checker. Review date: 2026-10-14.
Reviewed versions: case 1, rubric 1, fixture 1. Static review only; no candidate trial.

## Finding

1. P2: The rubric defines independent ratings but not an overall decision rule.
   `private/rubric.md:3-6` requires independent below/par/above assessments.
   `private/rubric.md:65` explicitly forbids compensating a semantic violation with speed/detail.
   This establishes a fidelity gate, but does not state whether a below result for mandatory
   contract closure, route-work reduction, resource accounting, or planned verification rejects
   the artifact. The public packet requires these, especially `public/request.md:9-13,108-118`.
   A semantically correct response memo alone gets below on criterion 3; its overall rejection
   is not specified. A judge could disagree on whether other above ratings compensate.
   Repair: state the acceptance policy explicitly, for example every applicable criterion at
   least par, with semantic and goal failures non-compensable. If no overall verdict is intended,
   say so and reserve aggregate acceptance to a named future policy. Do not invent numeric means.

## Findings that passed

- Fairness and closure: one public file supplies values, scope, syntax, methods, every matching
  rule, snapshot lifetime, caller-aliasing obligation, workload, output, and stop boundary.
  No private implementation fact is necessary to derive any behavioral vector. Reserved keys,
  root double slash, repeated names, duplicate handlers, wildcard base and ALL ordering are public.
  Build failure policy is a reasonable elaboration of public failure assumptions, not a demand
  to implement invalid-input validation or partial publication. Accept a simple stated fatal-build
  assumption without forcing recovery machinery that the packet excludes.
- Difficulty and value: moderate contract-design difficulty. Ordered multi-match output,
  distinct captures, immutable ownership and preparation costs provide real design interactions.
  A prepared scan is intentionally viable; no speculative trie or asymptotic improvement is needed.
  The problem evaluates a bounded proposed Spec, not full to-spec coordination or CLI adherence.
- Concrete judgment: criteria 1 and 2 require retained shapes, usable boundaries, ownership,
  invariants and build-to-match flow; 3 and 4 require a causal cost rationale and alternatives;
  5 requires observable full-result and work checks. Labels and architecture prose alone fail.
  Omitted mechanisms are consequential gaps only where guarantees could change.
- Applicability and evidence: verification, performance and work-reduction apply. Root-cause
  debugging is correctly N/A because no reproduced failure or measured bottleneck is supplied.
  Synthetic sizes and mixtures are named. Work counters, outputs, allocation, build and memory
  are future observations, not measured improvements. Product and method evidence are separated.
- Coverage and length: the vectors cover order, duplicates, conflicting captures, repeated and
  reserved names, root/slash/case, global/terminal wildcards, named emptiness, methods and misses.
  They are explicitly non-exhaustive. Public semantics also cover HEAD without fallback and
  generic uppercase methods; future generated checks should include these and caller mutation.
  The packet is compact enough for its boundary-rich contract. Private repetition serves judge
  obligations rather than imposing extra candidate reading. No phantom runner or runtime result
  appears; README and manifest correctly say execution has not started.

## Manual calibration

1. Prepared ordered scan: can meet par on all five after completing stated obligations.
   The outline omits complete signatures, descriptor fields, build failure policy and check recipes.
2. Conservative method/prefix selection: can meet par on all five. Soundness, ordinal merge and
   exact checks matter. This family description is not a complete evaluated Spec.
3. Most-specific trie plus ALL-first/shared captures: below fidelity; the semantic gate rejects it.
   This wrong example combines several obvious errors.
4. Complete-response memo alone: below reduction; the public varied-path goal excludes it.
   Overall rubric rejection needs the finding above resolved.
5. Unlisted sound representation: no algorithm-favoritism barrier found.
   Acceptance remains conditional on complete artifact evidence.

For the unlisted-family check, consider an immutable ordered array of per-route compiled matcher
closures over copied method/handler values. Each closure performs only request-derived work and
returns a fresh prototype-safe capture map or miss; collection retains array order and duplicates.
This is a representation-level admissibility argument, not a generated candidate Spec. The same
five obligations apply, including explaining preparation, costs and independently specified checks.
It need not use the private descriptor or prefix families to reach par.

The wrong trie is rejected directly by the public ordered multi-match example and criterion 1.
The supplied reference and alternative do not receive actual par scores: they are non-Spec outlines
with open proof obligations. They establish plausible feasibility and coarse discrimination only.
They do not test subtle near-miss Specs, e.g. an otherwise complete design that aliases caller data,
normalizes away a second slash, or claims route-work elimination without identifying the operation.
No runtime evidence, latency result, model performance, or full-answer judge calibration follows.
The calibration file accurately discloses these limits; do not promote it to passing trial evidence.

## Review boundary

Read case manifest, entire public packet, rubric, calibration, vectors, provenance and license;
also evaluation README/coverage, suite instructions/outline, four internal rubric sources,
and to-spec plus bounded author guidance. No source clone, author/source-worker history,
investigation notes, implementation, oracle, application, benchmark, or trial was consulted/run.
Source fidelity and license authenticity remain with the separate fidelity reviewer.
Only this review file was written. No case repair, agent delegation, memory update or commit.

## SHA-256 of reviewed files

Paths are relative to `/Users/arpit/Developer/workflow`. Hashes bind this static verdict.

- `skills/evaluations/README.md`
  `3e54da96505a42af179659c344064e5a3ebfbf749f1af475dae57654f623df4f`
- `skills/evaluations/coverage.yaml`
  `4b7d0470708fb25ca1f85a54920fbe11d8e7cf71e54fece2e6d4e47e3123deac`
- `skills/AGENTS.md`
  `29109a9bfc1d8a748cb1ce48302dfec8fbd035d98ab228c10e6a948dd44473be`
- `skills/outline.md`
  `2c5c400705e6d7da0f68534d1e7221bed08ad59d8ac9a591db5a435dff925d88`
- `skills/to-spec/SKILL.md`
  `62aa856e4ee49e3c9f5526c3d116b7c1fa82504a5f19832be79807e38368f7f4`
- `skills/to-spec/references/spec-author.md`
  `12c06b00cb880ded9d2a5df747dbcd71d5b3c898d148c4646a67755566d111e4`
- `skills/design-for-verification/SKILL.md`
  `08bf1b2133a912b0d044dfc0e8da9052fb933c6d3e5bc68ba27c8f9c58fa9717`
- `skills/design-for-performance/SKILL.md`
  `0df602c3d539c5230cf9dadca1578fa956942ecfbf6ed5cd8de295a56c086299`
- `skills/fix-root-causes/SKILL.md`
  `c11c199977a0252b1189ffa1a562c3947397ab0e010825d9c2c2901db88b7c77`
- `skills/work-reduction/SKILL.md`
  `37024ea35df63da9a17b04b1908c5ba62c5f158663b3fe308aeca8772f81e374`
- `skills/evaluations/cases/route-candidate-index-001/case.json`
  `d17ce688b5cec308f257d7a3f2932d885e7273dd41bb5ef7b735fa5883dc1c61`
- `skills/evaluations/cases/route-candidate-index-001/private/calibration.md`
  `946bdedb3ed08ced55cf38767daacce0a6d060638ff2018d4ad22eb35a357d88`
- `skills/evaluations/cases/route-candidate-index-001/private/provenance.md`
  `4be87385c396773bfa89f330489acb156b77aeea2e49e4579b5fb9676d40423e`
- `skills/evaluations/cases/route-candidate-index-001/private/rubric.md`
  `31bfae8886a7960d27b8dbbc3b2536db386bb21602dbf2808b4bb56b5c48b37b`
- `skills/evaluations/cases/route-candidate-index-001/private/source-LICENSE.txt`
  `a6ab98e5c77b9070c443eaff2ff81034a6f8cc05a7524d5098eb0f24defa0115`
- `skills/evaluations/cases/route-candidate-index-001/private/verification-vectors.md`
  `ba10437251bd4db8d954a2bd4331a25e3408de94601dc87d1d6a9e9a261291e7`
- `skills/evaluations/cases/route-candidate-index-001/public/request.md`
  `3bcf6372a12298399883a80c1271baea68a7675884139a3b1046f98003b35264`

## Repair recheck, 2026-10-14

Current verdict: PASS for this bounded static evaluation-design review.
The original P2 acceptance-policy finding is closed. The earlier review remains historical.

The repaired rubric's Overall decision requires all five criteria at par or above and preservation
of every binding public requirement. Every below rating requires revision; no averaging or
cross-criterion compensation is allowed. Missing material assessment evidence yields inconclusive.
It explicitly allows a concrete proposed verification recipe to reach par without executed tests,
measurements or runtime proof. These rules agree with the unchanged proposed-design public scope.
An unspecified future empirical result is therefore not itself missing required assessment evidence.

All three new near-miss probes are fair and self-contained:

1. Retaining mutable caller objects violates the public immutable snapshot and aliasing obligation.
   Criterion 2 below is justified unless an enforceable ownership boundary prevents mutation.
   The probe explicitly allows such a boundary, so it does not force a particular copying strategy.
2. Collapsing repeated slashes violates the public exact-text/slash rules and no-normalization rule.
   `/book//` is a discriminating input; criterion 1 below requires revision.
3. Omitting the operation removed/moved and added work violates the public causal work-accounting
   requirement. Criterion 3 below requires revision; measured speed is not required or substituted.

The probes improve static discrimination beyond the obvious multi-error wrong trie. Their labels
follow already-public obligations rather than hidden source knowledge. Prepared scans and sound
listed or unlisted indexing/compiled-matcher representations remain eligible for par on the same
obligations. No increased algorithmic complexity or exact private shape is required.

Limits: reread repaired rubric and calibration; rehashed the public packet to bind the unchanged
input. No full candidate Spec was authored or judged. No trial, source execution, benchmark,
reference implementation, empirical proof, case edit, delegation or commit occurred. The probes
are partial counterfactuals, not passing full-answer calibration or model-performance evidence.
Source fidelity remains outside this review. The case is still a proposal; this closes this review's
finding, not human approval or a claim that versions have already been frozen.

### Repair recheck SHA-256

- `skills/evaluations/cases/route-candidate-index-001/private/rubric.md`
  `250e83b20ec7f35e372c9fec8f86eae5a08de8638256df88d98b7fad4350fbfb`
- `skills/evaluations/cases/route-candidate-index-001/private/calibration.md`
  `bfe47a4c68b5ca63b7c2ed2ae203a73535edf797abf1d959129146716fed7521`
- `skills/evaluations/cases/route-candidate-index-001/public/request.md`
  `3bcf6372a12298399883a80c1271baea68a7675884139a3b1046f98003b35264`
